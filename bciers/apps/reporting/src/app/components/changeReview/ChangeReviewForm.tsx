"use client";
import { Suspense, use, useState } from "react";
import { actionHandler } from "@bciers/actions";
import { NavigationInformation } from "@reporting/src/app/components/taskList/types";
import MultiStepWrapperWithTaskList from "@bciers/components/form/MultiStepWrapperWithTaskList";
import { ReviewChanges } from "@reporting/src/app/components/changeReview/templates/ReviewChanges";
import { useRouter } from "next/navigation";
import { ReviewChangesDiffData } from "@reporting/src/app/components/changeReview/constants/types";
import ReasonForChangeForm from "@reporting/src/app/components/changeReview/templates/ReasonForChange";
import AlertNote from "@bciers/components/form/components/AlertNote";
import Loading from "@bciers/components/loading/SkeletonForm";
import {
  useValidationErrors,
  handleApiResponse,
  setClientError,
} from "@bciers/components/validationErrors";

interface ChangeReviewProps {
  versionId: number;
  initialFormData: any;
  navigationInformation: NavigationInformation;
  registrationPurpose: string;
  changesData: Promise<ReviewChangesDiffData>;
}

function ReviewChangesSection({
  changesData,
  registrationPurpose,
}: Readonly<{
  changesData: Promise<ReviewChangesDiffData>;
  registrationPurpose: string;
}>) {
  const { changed, facility_changes_exceed_limit } = use(changesData);

  return (
    <>
      {facility_changes_exceed_limit && (
        <AlertNote alertType="ALERT">
          The number of facility reports changed exceeds the maximum amount that
          can be displayed. Please refer to the final review page.
        </AlertNote>
      )}
      {(!facility_changes_exceed_limit || changed.length > 0) && (
        <ReviewChanges
          changes={changed}
          registrationPurpose={registrationPurpose}
        />
      )}
    </>
  );
}

export default function ChangeReviewForm({
  versionId,
  initialFormData,
  navigationInformation,
  registrationPurpose,
  changesData,
}: ChangeReviewProps) {
  const router = useRouter();
  const [formData, setFormData] = useState(initialFormData);
  const { setErrors, renderedErrors } = useValidationErrors();
  const [isRedirecting, setIsRedirecting] = useState<boolean>(false);
  const [reasonForChange, setReasonForChange] = useState(
    initialFormData.reason_for_change || "",
  );
  const [isSaving, setIsSaving] = useState<boolean>(false);

  const handleSubmit = async (canContinue: boolean) => {
    setErrors(undefined);
    if (!reasonForChange) {
      const message = "Reason for change is required.";
      setClientError(message, setErrors);
      return false;
    }
    const payload = {
      ...formData,
      reason_for_change: reasonForChange,
    };

    setIsSaving(true);

    const response = await actionHandler(
      `reporting/report-version/${versionId}`,
      "POST",
      `reporting/reports/${versionId}/review-changes`,
      {
        body: JSON.stringify(payload),
      },
    );

    const isSuccess = handleApiResponse(response, setErrors);

    if (isSuccess && canContinue) {
      setIsRedirecting(true);
      router.push(navigationInformation.continueUrl);
    }

    setIsSaving(false);
    return isSuccess;
  };

  return (
    <MultiStepWrapperWithTaskList
      initialStep={navigationInformation.headerStepIndex}
      steps={navigationInformation.headerSteps}
      taskListElements={navigationInformation.taskList}
      backUrl={navigationInformation.backUrl}
      continueUrl={navigationInformation.continueUrl}
      errors={renderedErrors}
      onSubmit={() => handleSubmit(true)}
      isRedirecting={isRedirecting}
      isSaving={isSaving}
      noFormSave={() => handleSubmit(false)}
      submitButtonDisabled={reasonForChange.trim() === ""}
    >
      <div className="pb-5">
        <Suspense fallback={<Loading />}>
          <ReviewChangesSection
            changesData={changesData}
            registrationPurpose={registrationPurpose}
          />
        </Suspense>
      </div>
      <ReasonForChangeForm
        reasonForChange={reasonForChange}
        onReasonChange={(val) => {
          setReasonForChange(val);
          setFormData({ ...formData, reason_for_change: val });
        }}
      />
    </MultiStepWrapperWithTaskList>
  );
}
