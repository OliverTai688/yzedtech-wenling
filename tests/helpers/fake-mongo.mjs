// 測試用的假 MongoDB（PRD-008 §3.2）：在本機隨機埠聽連線，只看得懂部落格用到的幾個指令，資料放在記憶體。
// 為什麼不用真的資料庫或另裝套件：測試不能碰到任何真的資料庫，也不需要下載資料庫程式；
// 而且這樣跑的是網站真正的連線程式（lib/db/mongo.ts）與真正的 mongodb 驅動，升級驅動時能測到。
import net from 'node:net';
import { BSON, Long, ObjectId } from 'mongodb';

const OP_REPLY = 1;
const OP_QUERY = 2004;
const OP_MSG = 2013;

const same = (a, b) => (a instanceof ObjectId || b instanceof ObjectId ? String(a) === String(b) : a === b);

/** 只支援網站用到的條件：等於（含 $eq）、陣列包含、$ne。其他條件直接報錯，免得悄悄回「找不到」而誤導測試 */
function matches(doc, filter = {}) {
  return Object.entries(filter).every(([key, condition]) => {
    let want = condition;
    let negate = false;
    if (condition && Object.getPrototypeOf(condition) === Object.prototype) {
      const operators = Object.keys(condition);
      if (operators.length !== 1 || !['$eq', '$ne'].includes(operators[0])) throw new Error(`unsupported filter ${key}: ${operators}`);
      want = condition[operators[0]];
      negate = operators[0] === '$ne';
    }
    const value = doc[key];
    const found = Array.isArray(value) ? value.some((item) => same(item, want)) : same(value, want);
    return found !== negate;
  });
}

function sorted(docs, sort = {}) {
  const keys = Object.entries(sort);
  return [...docs].sort((a, b) => {
    for (const [key, direction] of keys) {
      const [x, y] = [Number(a[key]), Number(b[key])];
      if (x !== y) return (x - y) * direction;
    }
    return 0;
  });
}

/** 啟動假資料庫，回傳連線字串 uri、close() 與 open()。close() 也用來模擬斷線：資料還在，open() 之後可以再連 */
export async function startFakeMongo() {
  const collections = {}; // { 集合名稱: [文件] }
  const table = (name) => (collections[name] ??= []);

  const cursor = (db, name, firstBatch) => ({ cursor: { id: Long.ZERO, ns: `${db}.${name}`, firstBatch }, ok: 1 });

  function run(command) {
    const name = Object.keys(command)[0];
    const target = command[name];
    const db = command.$db ?? 'admin';
    switch (name) {
      case 'hello':
      case 'ismaster':
      case 'isMaster':
        return { ismaster: true, isWritablePrimary: true, helloOk: true, minWireVersion: 0, maxWireVersion: 21, maxBsonObjectSize: 16777216, maxMessageSizeBytes: 48000000, maxWriteBatchSize: 100000, localTime: new Date(), ok: 1 };
      case 'ping':
      case 'endSessions':
      case 'killCursors':
      case 'createIndexes':
        return { ok: 1 };
      case 'find': {
        const found = sorted(table(target).filter((doc) => matches(doc, command.filter)), command.sort);
        return cursor(db, target, command.limit ? found.slice(0, Math.abs(command.limit)) : found);
      }
      case 'distinct':
        return { values: [...new Set(table(target).map((doc) => doc[command.key]))], ok: 1 };
      case 'aggregate': {
        // countDocuments：[{ $match }, { $limit }?, { $group }]
        const n = table(target).filter((doc) => matches(doc, command.pipeline[0].$match)).length;
        return cursor(db, target, n ? [{ _id: 1, n }] : []);
      }
      case 'insert':
        table(target).push(...command.documents);
        return { n: command.documents.length, ok: 1 };
      case 'delete': {
        let n = 0;
        for (const { q, limit } of command.deletes) {
          const gone = table(target).filter((doc) => matches(doc, q)).slice(0, limit || undefined);
          for (const doc of gone) table(target).splice(table(target).indexOf(doc), 1);
          n += gone.length;
        }
        return { n, ok: 1 };
      }
      case 'findAndModify': {
        const doc = table(target).find((item) => matches(item, command.query)) ?? null;
        if (doc && command.remove) table(target).splice(table(target).indexOf(doc), 1);
        else if (doc) Object.assign(doc, command.update.$set);
        return { value: doc, ok: 1 };
      }
      default:
        return { ok: 0, code: 59, codeName: 'CommandNotFound', errmsg: `fake-mongo: unsupported command ${name}` };
    }
  }

  function reply(socket, requestId, opCode, prefix, doc) {
    const body = Buffer.concat([prefix, BSON.serialize(doc, { ignoreUndefined: true })]);
    const header = Buffer.alloc(16);
    header.writeInt32LE(16 + body.length, 0);
    header.writeInt32LE(0, 4);
    header.writeInt32LE(requestId, 8);
    header.writeInt32LE(opCode, 12);
    socket.write(Buffer.concat([header, body]));
  }

  function handle(socket, message) {
    const requestId = message.readInt32LE(4);
    const opCode = message.readInt32LE(12);

    if (opCode === OP_QUERY) {
      // 驅動連線時的第一個招呼：flags(4)＋集合名稱(以 \0 結尾)＋skip(4)＋limit(4)＋BSON
      const start = message.indexOf(0, 20) + 1 + 8;
      const prefix = Buffer.alloc(20);
      prefix.writeInt32LE(1, 16); // 回覆一份文件
      return reply(socket, requestId, OP_REPLY, prefix, run(BSON.deserialize(message.subarray(start))));
    }
    if (opCode !== OP_MSG) return socket.destroy();

    const flags = message.readUInt32LE(16);
    const end = flags & 1 ? message.length - 4 : message.length; // 結尾可能有檢查碼
    let command = {};
    const sequences = {};
    for (let at = 20; at < end; ) {
      const kind = message[at];
      const size = message.readInt32LE(at + 1);
      const section = message.subarray(at + 1, at + 1 + size);
      if (kind === 0) {
        command = BSON.deserialize(section);
      } else {
        // 一次送多份文件（例如 insert 的 documents）
        const nameEnd = section.indexOf(0, 4);
        const docs = [];
        for (let i = nameEnd + 1; i < section.length; ) {
          const length = section.readInt32LE(i);
          docs.push(BSON.deserialize(section.subarray(i, i + length)));
          i += length;
        }
        sequences[section.toString('utf8', 4, nameEnd)] = docs;
      }
      at += 1 + size;
    }
    let answer;
    try {
      answer = run({ ...command, ...sequences });
    } catch (error) {
      answer = { ok: 0, code: 2, codeName: 'BadValue', errmsg: `fake-mongo: ${error.message}` };
    }
    if (!(flags & 2)) reply(socket, requestId, OP_MSG, Buffer.from([0, 0, 0, 0, 0]), answer);
  }

  const sockets = new Set();
  const server = net.createServer((socket) => {
    sockets.add(socket);
    socket.on('close', () => sockets.delete(socket));
    socket.on('error', () => {});
    let pending = Buffer.alloc(0);
    socket.on('data', (chunk) => {
      pending = Buffer.concat([pending, chunk]);
      while (pending.length >= 16 && pending.length >= pending.readInt32LE(0)) {
        const length = pending.readInt32LE(0);
        handle(socket, pending.subarray(0, length));
        pending = pending.subarray(length);
      }
    });
  });
  const listen = (port) => new Promise((resolve, reject) => server.once('error', reject).listen(port, '127.0.0.1', resolve));
  await listen(0);
  const { port } = server.address();

  return {
    uri: `mongodb://127.0.0.1:${port}/?directConnection=true`,
    open: () => listen(port),
    async close() {
      for (const socket of sockets) socket.destroy();
      await new Promise((resolve) => server.close(resolve));
    },
  };
}
