"use client";

import { useState } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import useKey from "@bciers/utils/src/useKey";

import { UUID } from "crypto";
import SingleStepTaskListForm from "@bciers/components/form/SingleStepTaskListForm";
import { RJSFSchema, UiSchema } from "@rjsf/utils";
import { IChangeEvent } from "@rjsf/core";
import {
  OperationInformationFormData,
  OperationInformationPartialFormData,
} from "./types";
import { actionHandler } from "@bciers/actions";
import {
  RegistrationPurposes,
  regulatedOperationPurposes,
} from "apps/registration/app/components/operations/registration/enums";
import {
  FormMode,
  FrontEndRoles,
  OperationTypes,
} from "@bciers/utils/src/enums";
import { useSessionRole } from "@bciers/utils/src/sessionUtils";
import Note from "@bciers/components/layout/Note";
import ConfirmChangeOfFieldModal from "@/registration/app/components/operations/registration/ConfirmChangeOfFieldModal";
import { useFileUploadWidget } from "@bciers/components/form/widgets/FileWidget";
import {
  useValidationErrors,
  handleApiResponse,
} from "@bciers/components/validationErrors";
import { validationUIConfig } from "@/administration/app/components/validationErrors/config";

const OperationInformationForm = ({
  formData,
  operationId,
  schema: initialSchema,
  eioSchema,
  generalSchema,
  uiSchema,
}: {
  formData: OperationInformationPartialFormData;
  operationId: UUID;
  schema: RJSFSchema;
  eioSchema: RJSFSchema;
  generalSchema: RJSFSchema;
  uiSchema: UiSchema;
}) => {
  const { setErrors, renderedErrors } = useValidationErrors({
    config: validationUIConfig,
  });
  const [schema, setSchema] = useState(initialSchema);
  const [confirmedFormData, setConfirmedFormData] = useState(formData);
  // Switching the purpose to EIO overwrites the type in the form,
  // so switching away has to restore this - otherwise the read-only Operation Type field
  // stays stuck on EIO and every later save fails validation
  const [savedType, setSavedType] = useState(formData.type);
  const [
    pendingChangeRegistrationPurpose,
    setPendingChangeRegistrationPurpose,
  ] = useState("");
  const [isConfirmPurposeChangeModalOpen, setIsConfirmPurposeChangeModalOpen] =
    useState<boolean>(false);
  const [key, resetKey] = useKey();
  const [formMode, setFormMode] = useState(FormMode.READ_ONLY);

  const router = useRouter();
  // To get the user's role from the session
  const role = useSessionRole();
  const searchParams = useSearchParams();

  const [fileWidgetContext, submitWithFiles] = useFileUploadWidget();

  const isRedirectedFromContacts = searchParams.get("from_contacts") as string;

  function checkMissingRepresentative(data: any) {
    if (data && data.status && data.registration_purpose) {
      return (
        data.status === "Registered" &&
        (!data.operation_representatives ||
          data.operation_representatives.length === 0)
      );
    } else return false;
  }
  const [isMissingRepresentative, setIsMissingRepresentative] = useState(
    checkMissingRepresentative(formData),
  );

  const updateConfirmedFormData = (newPurpose: string) => {
    const isEio =
      newPurpose === RegistrationPurposes.ELECTRICITY_IMPORT_OPERATION;
    const newFormData = {
      ...confirmedFormData,
      registration_purpose: newPurpose,
      // When switching to EIO, set the type to EIO since that's the only valid option,
      // and when switching away from EIO, put the saved type back
      type: isEio ? OperationTypes.EIO : savedType,
    };
    setConfirmedFormData(newFormData);

    if (isEio) {
      setSchema(eioSchema);
    } else {
      setSchema(generalSchema);
    }
  };

  const handleSubmit = async (data: {
    formData?: OperationInformationFormData;
  }) => {
    setErrors(undefined);
    const pathToRevalidate = `/operations/${operationId}`;

    const response = await submitWithFiles(
      data.formData,
      `registration/operations/${operationId}`,
      "POST",
      pathToRevalidate,
    );

    // Users get this error when they select a contact that's missing address information. We include a link to the Contacts page because the user has to fix the error from there, not here in the operation form.
    const fallbackKey = response?.error?.includes("Please return to Contacts")
      ? "operation_rep_required"
      : undefined;
    const isSuccess = handleApiResponse(response, setErrors, fallbackKey);
    if (!isSuccess) return { error: response?.error };

    setConfirmedFormData(response);
    setSavedType(response.type);

    if (!data.formData?.opted_in_operation) return;
    const response2 = await actionHandler(
      `registration/operations/${operationId}/registration/opted-in-operation-detail`,
      "PUT",
      pathToRevalidate,
      {
        body: JSON.stringify(data.formData?.opted_in_operation),
      },
    );

    const isSuccess2 = handleApiResponse(response2, setErrors);
    if (!isSuccess2) return { error: response2?.error };
  };

  const cancelRegistrationPurposeChange = () => {
    setPendingChangeRegistrationPurpose("");
    setFormMode(FormMode.EDIT); // Keep form in edit mode after remount
    resetKey();
    setIsConfirmPurposeChangeModalOpen(false);
  };

  const confirmRegistrationPurposeChange = () => {
    if (pendingChangeRegistrationPurpose !== "") {
      setErrors(undefined);
      updateConfirmedFormData(pendingChangeRegistrationPurpose);
      setFormMode(FormMode.EDIT); // Keep form in edit mode after remount
      resetKey();
      setIsConfirmPurposeChangeModalOpen(false);
    }
    setPendingChangeRegistrationPurpose("");
  };

  const handleSelectedPurposeChange = (newSelectedPurpose: string) => {
    if (newSelectedPurpose && confirmedFormData.registration_purpose) {
      setIsConfirmPurposeChangeModalOpen(true);
      setPendingChangeRegistrationPurpose(newSelectedPurpose);
    }
  };

  return (
    <>
      {isRedirectedFromContacts && !role.includes("cas_") && (
        <Note variant="important">
          To remove the current operation representative, please select a new
          contact to replace them.
        </Note>
      )}
      <ConfirmChangeOfFieldModal
        open={isConfirmPurposeChangeModalOpen}
        onCancel={cancelRegistrationPurposeChange}
        onConfirm={confirmRegistrationPurposeChange}
        modalText={
          <>
            <div>
              Are you sure you want to change your registration purpose? If you
              proceed,
            </div>
            <ul className="list-disc pl-5 mt-2">
              <li>
                Some operation information you have entered will be deleted.
              </li>
              <li>
                If this operation’s report is in progress, it will be deleted
                and restarted.
              </li>
              <li>Past years’ reports will be unaffected.</li>
            </ul>
          </>
        }
        confirmButtonText="Change registration purpose"
      />
      <SingleStepTaskListForm
        key={key}
        allowEdit={!role.includes("cas_")}
        mode={formMode}
        errors={renderedErrors}
        schema={schema}
        uiSchema={uiSchema}
        formData={confirmedFormData ?? {}}
        onSubmit={handleSubmit}
        onChange={(e: IChangeEvent) => {
          setErrors(undefined);
          const newSelectedPurpose = e.formData?.section3?.registration_purpose;
          if (newSelectedPurpose !== confirmedFormData.registration_purpose) {
            handleSelectedPurposeChange(newSelectedPurpose);
          }
          setIsMissingRepresentative(checkMissingRepresentative(e.formData));
        }}
        onCancel={() => router.push("/operations")}
        formContext={{
          operationId,
          isRegulatedOperation: regulatedOperationPurposes.includes(
            confirmedFormData.registration_purpose as RegistrationPurposes,
          ),
          isOptedOut:
            formData.opted_in_operation?.final_reporting_year !== null,
          isCasDirector: role === FrontEndRoles.CAS_DIRECTOR,
          isEio: confirmedFormData.registration_purpose?.match(
            RegistrationPurposes.ELECTRICITY_IMPORT_OPERATION.valueOf(),
          ),
          status: confirmedFormData.status,
          // Internal users can't edit the operation, so only external users see the alert
          missing_representative_alert:
            isMissingRepresentative && !role.includes("cas_"),
          ...fileWidgetContext,
        }}
      />
    </>
  );
};

export default OperationInformationForm;
