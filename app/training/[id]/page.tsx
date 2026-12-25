import { notFound } from 'next/navigation';
import OfferingDetail from '../../../src/components/offering/OfferingDetail';
import CourseCommerce from '../../../src/components/commerce/CourseCommerce';
import { offeringShare } from '../../../lib/share';
import { commerceIds } from '../../../src/content/commerce';
import { offeringContent } from '../../../src/content/offerings';
import { certificationCourses, courseBlurbs, offeringMeta, offeringsContent, pageMeta, siteLinks, thetaTrainingCourses, workshopCourses } from '../../../src/data';

const allTrainingItems = [...thetaTrainingCourses, ...certificationCourses, ...workshopCourses];

interface TrainingDetailPageProps {
  params: Promise<{ id: string }>;
}

export function generateStaticParams() {
  return allTrainingItems.map((item) => ({ id: item.id }));
}

// <title> 是課程名稱加學苑名，description 是文案集 Home Block 4 的一句話（courseBlurbs）。
export async function generateMetadata({ params }: TrainingDetailPageProps) {
  const { id } = await params;
  const course = allTrainingItems.find((c) => c.id === id);
  if (!course) {
    return pageMeta.home;
  }
  return { ...offeringMeta(offeringContent[id]?.title ?? course.name, courseBlurbs[id]), ...offeringShare(id) };
}

// 課程詳細頁（PLN-006 P3；提案見 proposals/pages-v2/course-detail/PAGE.md）。與服務詳細頁共用 OfferingDetail；
// 希塔療癒三門課另外顯示「學習路徑」，標出這門課在三階中的位置。
// 三修（2026-12）：H1 用確認稿的完整課名；費用改成確認稿「課程資訊、費用與報名須知」裡的方案表，
// 頁首不再另放一行費用。主題工作坊依確認稿 W01 歸入培訓。
export default async function Page({ params }: TrainingDetailPageProps) {
  const { id } = await params;
  const theta = thetaTrainingCourses.find((c) => c.id === id);
  const cert = certificationCourses.find((c) => c.id === id);
  const workshop = workshopCourses.find((c) => c.id === id);
  const course = theta ?? cert ?? workshop;
  if (!course) {
    notFound();
  }
  // 提案 E 兩頁試行（PRD-006）：希塔基礎 DNA 改用經典商品頁版面，其他課程維持 OfferingDetail。
  if (theta && commerceIds.includes(id)) {
    return <CourseCommerce id={id} />;
  }
  const labels = offeringsContent;

  return (
    <OfferingDetail
      route="course-detail"
      back={{ label: labels.detail.courseBack, href: '/training' }}
      eyebrow={theta ? labels.training.thetaTrack : cert ? labels.training.reikiTrack : labels.training.workshopTrack}
      title={offeringContent[id]?.title ?? course.name}
      cta={{ label: labels.detail.courseCta, href: course.ctaLink ?? siteLinks.line }}
      content={offeringContent[id]}
      fallbackDescription={courseBlurbs[id]}
      path={
        theta
          ? {
              label: labels.training.thetaTrack,
              steps: thetaTrainingCourses.map((c) => ({
                id: c.id,
                name: c.level,
                href: `/training/${c.id}`,
                current: c.id === id,
              })),
            }
          : undefined
      }
    />
  );
}
