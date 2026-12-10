import { HasReportVersion } from "@reporting/src/app/utils/defaultPageFactoryTypes";
import { getReportVerificationStatus } from "@reporting/src/app/utils/getReportVerificationStatus";
import { getIsSupplementaryReport } from "@reporting/src/app/utils/getIsSupplementaryReport";
import { getReportVersionDetails } from "@reporting/src/app/utils/getReportVersionDetails";
import { getNavigationInformation } from "@reporting/src/app/components/taskList/navigationInformation";

import {
  HeaderStep,
  ReportingPage,
} from "@reporting/src/app/components/taskList/types";
import ChangeReviewForm from "./ChangeReviewForm";
import { getRegistrationPurpose } from "@reporting/src/app/utils/getRegistrationPurpose";
import { getChangeReviewData } from "@reporting/src/app/utils/getReviewChangesData";
import { ReviewChangesDiffData } from "@reporting/src/app/components/changeReview/constants/types";

export default async function ChangeReviewPage({
  version_id,
}: HasReportVersion) {
  // 🚀 Fetch independent page data in parallel
  const [
    initialFormData,
    changesData,
    isSupplementaryReport,
    { show_verification_page: showVerificationPage },
    { registration_purpose: registrationPurpose },
  ] = await Promise.all([
    getReportVersionDetails(version_id),
    getChangeReviewData(version_id) as Promise<ReviewChangesDiffData>,
    getIsSupplementaryReport(version_id),
    getReportVerificationStatus(version_id),
    getRegistrationPurpose(version_id),
  ]);

  // Build task list
  const navInfo = await getNavigationInformation(
    HeaderStep.SignOffSubmit,
    ReportingPage.ChangeReview,
    version_id,
    "",
    {
      skipVerification: !showVerificationPage,
      skipChangeReview: !isSupplementaryReport,
    },
  );

  return (
    <>
      <ChangeReviewForm
        versionId={version_id}
        initialFormData={initialFormData}
        navigationInformation={navInfo}
        registrationPurpose={registrationPurpose}
        changesData={changesData}
      />
    </>
  );
}
