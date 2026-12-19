// 依 spec.json 產生提案 docx（A4 橫式，Arial＋微軟正黑體）
const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, ImageRun, Table, TableRow, TableCell, WidthType, ShadingType, AlignmentType,
        HeadingLevel, LevelFormat, PageOrientation, BorderStyle, Footer, PageNumber, TableOfContents } = require('docx');
const spec = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const OUT = process.argv[3];
const FONT = { ascii: 'Arial', hAnsi: 'Arial', eastAsia: process.env.EA || 'Microsoft JhengHei', cs: 'Arial' };
const W = 14570; // 內容寬（A4 橫式 16838 − 左右邊界 1134×2）
const border = { style: BorderStyle.SINGLE, size: 4, color: 'D9D3C7' };
const borders = { top: border, bottom: border, left: border, right: border };

function runs(text, opts = {}) {
  // **粗體** 標記
  const parts = String(text).split(/(\*\*[^*]+\*\*)/).filter(Boolean);
  return parts.map(p => p.startsWith('**') ? new TextRun({ text: p.slice(2, -2), bold: true, font: FONT, ...opts }) : new TextRun({ text: p, font: FONT, ...opts }));
}
function para(text, o = {}) { return new Paragraph({ children: runs(text, o.run || {}), spacing: { after: 100, line: 300 }, ...(o.p || {}) }); }
function table(rows, widths, header = true) {
  const total = widths.reduce((a, b) => a + b, 0);
  const ws = widths.map(w => Math.round(w / total * W));
  ws[ws.length - 1] += W - ws.reduce((a, b) => a + b, 0);
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: ws,
    rows: rows.map((r, i) => new TableRow({
      tableHeader: header && i === 0,
      children: r.map((c, j) => new TableCell({
        borders, width: { size: ws[j], type: WidthType.DXA },
        shading: header && i === 0 ? { fill: 'F4F1EB', type: ShadingType.CLEAR, color: 'auto' } : undefined,
        margins: { top: 70, bottom: 70, left: 110, right: 110 },
        children: String(c).split('\n').map(line => new Paragraph({ children: runs(line, { size: 20, bold: header && i === 0 ? true : undefined }), spacing: { after: 40, line: 276 } })),
      })),
    })),
  });
}
const children = [];
for (const [bi, b] of spec.blocks.entries()) {
  if (b.t === 'title') {
    children.push(new Paragraph({ children: runs(b.sub, { size: 22, color: '736D63' }), spacing: { after: 60 } }));
    children.push(new Paragraph({ heading: HeadingLevel.TITLE, children: runs(b.text) }));
  } else if (b.t === 'h1') children.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: runs(b.text), pageBreakBefore: !!b.br }));
  else if (b.t === 'h2') children.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(b.text) }));
  else if (b.t === 'h3') children.push(new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(b.text) }));
  else if (b.t === 'p') children.push(para(b.text));
  else if (b.t === 'note') children.push(new Paragraph({ children: runs(b.text, { size: 19, color: '55524B' }), shading: { fill: 'E3ECF3', type: ShadingType.CLEAR, color: 'auto' }, spacing: { before: 60, after: 140, line: 288 }, indent: { left: 120, right: 120 } }));
  else if (b.t === 'ul') for (const x of b.items) children.push(new Paragraph({ numbering: { reference: 'bul', level: 0 }, children: runs(x), spacing: { after: 60, line: 288 } }));
  else if (b.t === 'ol') for (const x of b.items) children.push(new Paragraph({ numbering: { reference: b.ref || 'num', level: 0 }, children: runs(x), spacing: { after: 60, line: 288 } }));
  else if (b.t === 'table') { children.push(table(b.rows, b.widths, b.header !== false)); if (bi < spec.blocks.length - 1) children.push(new Paragraph({ children: [], spacing: { after: 100 } })); }
  else if (b.t === 'img') {
    if (b.label) children.push(new Paragraph({ children: [new TextRun({ text: b.label, bold: true, font: FONT, size: 20, color: b.label.startsWith('Before') ? '93670F' : '4A7355' })], spacing: { before: 120, after: 60 }, keepNext: true }));
    children.push(new Paragraph({ alignment: AlignmentType.CENTER, keepNext: !!b.caption, children: [new ImageRun({ type: /\.jpe?g$/i.test(b.path) ? 'jpg' : 'png', data: fs.readFileSync(b.path), transformation: { width: b.w, height: b.h },
      altText: { title: b.caption || b.label || '示意圖', description: b.caption || b.label || '示意圖', name: 'img' } })] }));
    if (b.caption) children.push(new Paragraph({ alignment: AlignmentType.CENTER, children: runs(b.caption, { size: 18, color: '736D63' }), spacing: { after: 160 } }));
  } else if (b.t === 'toc') children.push(new TableOfContents('目錄', { hyperlink: true, headingStyleRange: '1-2' }));
  else if (b.t === 'br') children.push(new Paragraph({ children: [], pageBreakBefore: true }));
}
const H = (size, before, after, color) => ({ run: { font: FONT, size, bold: true, color }, paragraph: { spacing: { before, after }, keepNext: true, keepLines: true } });
const doc = new Document({
  creator: '豐盛之翼學苑官網提案', title: spec.title,
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { font: FONT, size: 44, bold: true }, paragraph: { spacing: { before: 0, after: 200 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...H(32, 320, 160, '1B1A17'), paragraph: { spacing: { before: 320, after: 160 }, keepNext: true, keepLines: true, outlineLevel: 0, border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: 'B07A2A', space: 4 } } } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...H(26, 240, 120, '8A5415'), paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, keepLines: true, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true, ...H(22, 180, 80, '1B1A17'), paragraph: { spacing: { before: 180, after: 80 }, keepNext: true, keepLines: true, outlineLevel: 2 } },
    ],
  },
  numbering: { config: [
    { reference: 'bul', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 440, hanging: 260 } } } }] },
    { reference: 'num', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 440, hanging: 300 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 1000, bottom: 1000, left: 1134, right: 1134 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ font: FONT, size: 16, color: '736D63', children: [spec.footer + '　', PageNumber.CURRENT] })] })] }) },
    children,
  }],
});
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(OUT, buf); console.log('wrote', OUT, buf.length); });
