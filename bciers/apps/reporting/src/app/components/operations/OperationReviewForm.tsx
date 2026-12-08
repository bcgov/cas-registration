"use client";

import React, { useState } from "react";
import MultiStepFormWithTaskList from "@bciers/components/form/MultiStepFormWithTaskList";
import SimpleModal from "@bciers/components/modal/SimpleModal";
import ActivityRemovalModal from "@reporting/src/app/components/shared/ActivityRemovalModal";
import { RJSFSchema } from "@rjsf/utils";
import {
  buildOperationReviewSchema,
  buildOperationReviewUiSchema,
} from "@reporting/src/data/jsonSchema/operations";
import { actionHandler } from "@bciers/actions";
import { useRouter } from "next/navigation";
import {
  HeaderStep,
  NavigationInformation,
  ReportingPage,
} from "@reporting/src/app/components/taskList/types";
import { SyncFacilitiesButton } from "@reporting/src/data/jsonSchema/reviewFacilities/reviewFacilitiesInfoText";
import { useSnackbar } from "@bciers/components/snackbar";
import { getNavigationInformation } from "@reporting/src/app/components/taskList/navigationInformation";
import { getUpdatedReportOperationDetails } from "@reporting/src/app/utils/getUpdatedReportOperationDetails";
import {
  Activity,
  RegulatedProduct,
  ReportOperationRepresentative,
} from "./types";
import {
  useValidationErrors,
  handleApiResponse,
  ValidationItem,
  setClientError,
} from "@bciers/components/validationErrors";
import type { ValidationMessageKey } from "@reporting/src/app/components/validationErrors/types";
import { validationUIConfig } from "@reporting/src/app/components/validationErrors/config";

interface Props {
  formData: any;
  version_id: number;
  schema: RJSFSchema;
  navigationInformation: NavigationInformation;
  reportType: string;
  reportingYear: number;
  allActivities: Activity[];
  allRegulatedProducts: RegulatedProduct[];
  allRepresentatives: ReportOperationRepresentative[];
  facilityId: string;
  isSyncAllowed: boolean;
  reportedProductIds: number[];
  reportedActivityIds: number[];
}

export default function OperationReviewForm({
  formData,
  version_id,
  schema,
  navigationInformation,
  reportType,
  reportingYear,
  allActivities,
  allRegulatedProducts,
  allRepresentatives,
  facilityId,
  isSyncAllowed,
  reportedProductIds,
  reportedActivityIds,
}: Readonly<Props>) {
  const [pendingChangeReportType, setPendingChangeReportType] =
    useState<string>();
  const [formDataState, setFormDataState] = useState<any>(formData);
  const [formDataBeforeProductRemoval, setFormDataBeforeProductRemoval] =
    useState<any>();
  const [removedProductName, setRemovedProductName] = useState<string>();
  const [formDataBeforeActivityRemoval, setFormDataBeforeActivityRemoval] =
    useState<any>();
  const [removedActivityName, setRemovedActivityName] = useState<string>();
  const [pageSchema, setPageSchema] = useState(schema);
  const [representatives, setRepresentatives] = useState(allRepresentatives);
  const [hasReps, setHasReps] = useState(allRepresentatives.length > 0);

  const missingOperationRepresentativeError: ValidationItem<ValidationMessageKey> =
    {
      key: "missing_operation_representative",
      error: {
        severity: "Error",
        context: {
          operation_id: formData.operation_id,
          operation_name: formData.operation_name,
        },
      },
    };

  const { setErrors, renderedErrors } = useValidationErrors({
    config: validationUIConfig,
    initialErrors: hasReps ? undefined : [missingOperationRepresentativeError],
  });

  const [apiError, setApiError] = useState<string | null>(null);
  const { showSnackbar } = useSnackbar();
  const [navigationInfo, setNavigationInfo] = useState(navigationInformation);

  const router = useRouter();

  const saveHandler = async () => {
    const method = "POST";
    const endpoint = `reporting/report-version/${version_id}/report-operation`;
    const pathToRevalidate = `reporting/report-version/${version_id}/review-operation-information`;
    const response = await actionHandler(endpoint, method, pathToRevalidate, {
      body: JSON.stringify(formDataState),
    });

    return handleApiResponse(response, setErrors);
  };

  const onChangeHandler = (data: { formData: any }) => {
    const updatedFormData = data.formData;
    if (
      updatedFormData?.operation_report_type !== undefined &&
      updatedFormData?.operation_report_type !==
        formDataState?.operation_report_type
    ) {
      setPendingChangeReportType(updatedFormData.operation_report_type);
    }

    const removedReportedProductIds = (
      formDataState?.regulated_products ?? []
    ).filter(
      (id: number) =>
        reportedProductIds.includes(id) &&
        !updatedFormData?.regulated_products?.includes(id),
    );
    if (removedReportedProductIds.length > 0) {
      setFormDataBeforeProductRemoval(formDataState);
      setRemovedProductName(
        allRegulatedProducts
          .filter((product) => removedReportedProductIds.includes(product.id))
          .map((product) => product.name)
          .join(", "),
      );
    }

    const removedReportedActivityIds = (formDataState?.activities ?? []).filter(
      (id: number) =>
        reportedActivityIds.includes(id) &&
        !updatedFormData?.activities?.includes(id),
    );
    if (removedReportedActivityIds.length > 0) {
      setFormDataBeforeActivityRemoval(formDataState);
      setRemovedActivityName(
        allActivities
          .filter((activity) =>
            removedReportedActivityIds.includes(activity.id),
          )
          .map((activity) => activity.name)
          .join(", "),
      );
    }

    setFormDataState(updatedFormData);
  };

  const cancelProductRemoval = () => {
    setFormDataState(formDataBeforeProductRemoval);
    setFormDataBeforeProductRemoval(undefined);
  };

  const confirmProductRemoval = () => {
    setFormDataBeforeProductRemoval(undefined);
  };

  const cancelActivityRemoval = () => {
    setFormDataState(formDataBeforeActivityRemoval);
    setFormDataBeforeActivityRemoval(undefined);
  };

  const confirmActivityRemoval = () => {
    setFormDataBeforeActivityRemoval(undefined);
  };

  const handleSync = async () => {
    const newData = await getUpdatedReportOperationDetails(version_id);
    if (newData.error) {
      const message = newData.error;
      setClientError(message, setErrors);
      return;
    }

    // Fetch before updating state so schema and form data change in the same render;
    // otherwise selected representative ids may not exist in the new options
    const updatedNavigationInfo = await getNavigationInformation(
      HeaderStep.OperationInformation,
      ReportingPage.ReviewOperationInfo,
      version_id,
      facilityId,
    );

    setPageSchema(
      buildOperationReviewSchema(
        newData,
        reportingYear,
        allActivities,
        allRegulatedProducts,
        newData.all_representatives,
        reportType,
        newData.show_regulated_products,
        newData.show_boro_id,
        newData.show_activities,
        isSyncAllowed,
      ),
    );

    setNavigationInfo(updatedNavigationInfo);
    setFormDataState(newData.report_operation);

    const reps = newData.all_representatives || [];
    setRepresentatives(reps);
    const hasUpdatedReps = reps.length > 0;
    setHasReps(hasUpdatedReps);

    if (!hasUpdatedReps) {
      setErrors([missingOperationRepresentativeError]);
    } else {
      setErrors(undefined);
      showSnackbar("Changes synced successfully");
    }
  };

  const uiSchema = buildOperationReviewUiSchema(
    allActivities,
    allRegulatedProducts,
    representatives,
    formData.operation_id,
    formData.operation_name,
  );

  const confirmReportTypeChange = async () => {
    const method = "POST";
    const endpoint = `reporting/report-version/${version_id}/change-report-type`;
    const response = await actionHandler(endpoint, method, "", {
      body: JSON.stringify({ report_type: pendingChangeReportType }),
    });

    if (response && !response.error) {
      router.push(`/reports/${response}/review-operation-information`);
    } else {
      setApiError("Failed to change the report type. Please try again.");
    }
  };

  const cancelReportTypeChange = () => {
    setFormDataState(formData);
    setApiError(null);
    setPendingChangeReportType(undefined);
  };

  return (
    <>
      <SimpleModal
        title="Confirmation"
        open={pendingChangeReportType !== undefined}
        onCancel={cancelReportTypeChange}
        onConfirm={confirmReportTypeChange}
        confirmText="Change report type"
      >
        {apiError ? (
          <div className="text-[red]">{apiError}</div>
        ) : (
          <>
            Are you sure you want to change your report type to{" "}
            <strong>{pendingChangeReportType}</strong>? If you proceed, all of
            the form data you have entered will be lost.
          </>
        )}
      </SimpleModal>
      <SimpleModal
        title="Confirmation"
        open={formDataBeforeProductRemoval !== undefined}
        onCancel={cancelProductRemoval}
        onConfirm={confirmProductRemoval}
        confirmText="Remove product"
      >
        Are you sure you want to remove <strong>{removedProductName}</strong>?
        If you proceed, any data entered for this product will be removed from
        this report.
      </SimpleModal>
      <ActivityRemovalModal
        open={formDataBeforeActivityRemoval !== undefined}
        activityName={removedActivityName}
        onCancel={cancelActivityRemoval}
        onConfirm={confirmActivityRemoval}
      />
      <MultiStepFormWithTaskList
        initialStep={navigationInfo.headerStepIndex}
        steps={navigationInfo.headerSteps}
        taskListElements={navigationInfo.taskList}
        schema={pageSchema}
        uiSchema={{
          ...uiSchema,
          ...(isSyncAllowed && {
            sync_button: {
              ...uiSchema.sync_button,
              "ui:FieldTemplate": SyncFacilitiesButton,
              "ui:options": {
                onSync: handleSync,
              },
            },
          }),
        }}
        formContext={{
          reportingYear,
          pulpAndPaperHelpActive: Number(reportingYear) > 2024,
        }}
        formData={formDataState}
        saveButtonDisabled={!hasReps}
        submitButtonDisabled={!hasReps}
        onSubmit={saveHandler}
        onChange={onChangeHandler as (data: object) => void}
        backUrl={navigationInfo.backUrl}
        continueUrl={navigationInfo.continueUrl}
        errors={renderedErrors}
        backButtonText="Back to All Reports"
      />
    </>
  );
}
