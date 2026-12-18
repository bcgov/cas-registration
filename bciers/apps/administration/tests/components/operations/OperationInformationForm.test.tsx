import { RJSFSchema } from "@rjsf/utils";
import OperationInformationForm from "@/administration/app/components/operations/OperationInformationForm";
import {
  actionHandler,
  getOperationWithDocuments,
  useSearchParams,
  useSessionRole,
} from "@bciers/testConfig/mocks";
import {
  createAdministrationOperationInformationSchema,
  createAdministrationOperationInformationUiSchema,
} from "apps/administration/app/data/jsonSchema/operationInformation/administrationOperationInformation";
import { FrontEndRoles, OperationStatus } from "@bciers/utils/src/enums";
import { expect } from "vitest";
import userEvent from "@testing-library/user-event";
import { RegistrationPurposes } from "@/registration/app/components/operations/registration/enums";
import {
  naicsCodesMock,
  reportingActivitiesMock,
  reportingYearsMock,
  businessStructuresMock,
  contactsMock,
  regulatedProductsMock,
  registrationPurposesMock,
} from "./mocks";
import {
  getBusinessStructures,
  getContacts,
  getNaicsCodes,
  getRegistrationPurposes,
  getRegulatedProducts,
  getReportingActivities,
  getReportingYears,
} from "@bciers/actions/api";
import { act, fireEvent, render, screen, within } from "@testing-library/react";

useSessionRole.mockReturnValue("industry_user_admin");

useSearchParams.mockReturnValue({
  get: vi.fn(),
});

vi.mock("@bciers/actions/api", () => ({
  getNaicsCodes: vi.fn(),
  getReportingYears: vi.fn(),
  getContacts: vi.fn(),
  getRegulatedProducts: vi.fn(),
  getRegistrationPurposes: vi.fn(),
  getReportingActivities: vi.fn(),
  getBusinessStructures: vi.fn(),
}));

// Just using a simple schema for testing purposes
const testSchema: RJSFSchema = {
  type: "object",
  properties: {
    section1: {
      title: "Section 1",
      type: "object",
      properties: {
        name: {
          type: "string",
          title: "Operation Name",
        },
      },
    },
    section2: {
      title: "Section 2",
      type: "object",
      properties: {
        type: {
          type: "string",
          title: "Operation Type",
        },
      },
    },
  },
};

const testSchemaWithOpt: RJSFSchema = {
  type: "object",
  properties: {
    section1: {
      title: "Section 1",
      type: "object",
      properties: {
        name: {
          type: "string",
          title: "Operation Name",
        },
      },
    },
    section2: {
      title: "Section 2",
      type: "object",
      properties: {
        type: {
          type: "string",
          title: "Operation Type",
        },
      },
    },
    section3: {
      title: "Section 3",
      type: "object",
      properties: {
        opted_in_operation: {
          type: "object",
          properties: {
            meets_section_3_emissions_requirements: {
              type: "boolean",
            },
            meets_electricity_import_operation_criteria: {
              type: "boolean",
            },
            meets_entire_operation_requirements: {
              type: "boolean",
            },
            meets_section_6_emissions_requirements: {
              type: "boolean",
            },
            meets_naics_code_11_22_562_classification_requirements: {
              type: "boolean",
            },
            meets_producing_gger_schedule_a1_regulated_product: {
              type: "boolean",
            },
            meets_reporting_and_regulated_obligations: {
              type: "boolean",
            },
            meets_notification_to_director_on_criteria_change: {
              type: "boolean",
            },
          },
        },
      },
    },
  },
};

const formData = {
  name: "Operation 3",
  type: "Single Facility Operation",
  naics_code_id: 1,
  secondary_naics_code_id: 2,
  operation_has_multiple_operators: true,
  activities: [1, 2],
  boundary_map: JSON.stringify({
    id: 1,
    name: "testboundary.pdf",
    status: "Clean",
  }),
  process_flow_diagram: JSON.stringify({
    id: 2,
    name: "processflow.pdf",
    status: "Clean",
  }),
  multiple_operators_array: [
    {
      mo_is_extraprovincial_company: false,
      mo_legal_name: "Videl",
      mo_trade_name: "Saiyaman 2",
      mo_business_structure: "BC Corporation",
      mo_cra_business_number: "0123456789",
      mo_bc_corporate_registry_number: "abc0123456",
      mo_attorney_street_address: "test st",
      mo_municipality: "Victoria",
      mo_province: "BC",
      mo_postal_code: "V1V1V1",
    },
  ],
  operation_representatives: [],
  registration_purpose: RegistrationPurposes.REPORTING_OPERATION,
  regulated_products: [2],
};

const optInFormData = {
  name: "Operation 5",
  type: "Single Facility Operation",
  registration_purpose: RegistrationPurposes.OPTED_IN_OPERATION,
  opted_in_operation: {
    meets_section_3_emissions_requirements: true,
    meets_electricity_import_operation_criteria: true,
    meets_entire_operation_requirements: true,
    meets_section_6_emissions_requirements: true,
    meets_naics_code_11_22_562_classification_requirements: true,
    meets_producing_gger_schedule_a1_regulated_product: true,
    meets_reporting_and_regulated_obligations: true,
    meets_notification_to_director_on_criteria_change: true,
    final_reporting_year: null,
  },
};

const newEntrantFormData = {
  name: "Operation 5",
  type: "Single Facility Operation",
  registration_purpose: RegistrationPurposes.NEW_ENTRANT_OPERATION,
  new_entrant_application: JSON.stringify({
    name: "newEntrantApp.pdf",
    status: "Clean",
  }),
};

const operationId = "8be4c7aa-6ab3-4aad-9206-0ef914fea063";

describe("the OperationInformationForm component", () => {
  beforeEach(() => {
    vi.clearAllMocks();

    vi.mocked(getNaicsCodes).mockResolvedValue(naicsCodesMock);
    vi.mocked(getReportingYears).mockResolvedValue(reportingYearsMock);
    vi.mocked(getContacts).mockResolvedValue(contactsMock);
    vi.mocked(getRegulatedProducts).mockResolvedValue(regulatedProductsMock);
    vi.mocked(getRegistrationPurposes).mockResolvedValue(
      registrationPurposesMock,
    );
    vi.mocked(getReportingActivities).mockResolvedValue(
      reportingActivitiesMock,
    );
    vi.mocked(getBusinessStructures).mockResolvedValue(businessStructuresMock);
  });
  it("renders the OperationInformationForm component", async () => {
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={{ type: "Single Facility Operation" }}
        schema={testSchema}
        uiSchema={uiSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchema}
      />,
    );

    expect(screen.getByText(/Operation Name/i)).toBeVisible();
    expect(screen.getByText(/Single Facility Operation/i)).toHaveAttribute(
      "class",
      "read-only-widget whitespace-pre-line",
    );

    expect(screen.getByRole("button", { name: "Edit" })).toBeVisible();
    expect(screen.getByRole("button", { name: "Back" })).toBeVisible();
  });

  it("should render the form with the correct values for a non-EIO when formData is provided", async () => {
    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        formData.registration_purpose,
        OperationStatus.REGISTERED,
      );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={formData}
        schema={createdFormSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={createdFormSchema}
        uiSchema={uiSchema}
      />,
    );
    //name
    expect(screen.getByText(/Operation 3/i)).toBeVisible();
    // type
    expect(screen.getByText(/Single Facility Operation/i)).toBeVisible();
    // primary naics code
    expect(screen.getByText(/Oil and gas extraction/i)).toBeVisible();
    // secondary
    expect(screen.getByText(/Bituminous coal mining/i)).toBeVisible();
    // 2 file inputs
    expect(screen.getByText(/Process Flow Diagram/i)).toBeVisible();
    expect(screen.getByText(/Boundary Map/i)).toBeVisible();
    expect(screen.getByText(/testboundary.pdf/i)).toBeVisible();
    expect(screen.getByText(/processflow.pdf/i)).toBeVisible();
    expect(
      screen.getAllByRole("button", {
        name: /preview/i,
      }),
    ).toHaveLength(2);
    // multiple operators
    expect(
      screen.getByText(/Does the operation have multiple operators/i),
    ).toBeVisible();
    expect(screen.getByText(/Yes/i)).toBeVisible();
    expect(screen.getByText(/Videl/i)).toBeVisible(); // legal name
    expect(screen.getByText(/Saiyaman 2/i)).toBeVisible(); // trade name
    expect(screen.getByText(/BC Corporation/i)).toBeVisible(); // business structure
    expect(screen.getByText(/0123456789/i)).toBeVisible(); // business number
    expect(screen.getByText(/abc0123456/i)).toBeVisible(); // registry number
    expect(screen.getByText(/test st/i)).toBeVisible(); // adress
    expect(screen.getByText(/Victoria/i)).toBeVisible(); //municipality
    expect(screen.getByText(/British Columbia/i)).toBeVisible(); // province
    expect(screen.getByText(/V1V1V1/i)).toBeVisible(); // postal code

    // registration info & purpose
    expect(
      screen.getByText(
        /The purpose of this registration is to register as a:/i,
      ),
    ).toBeVisible();
    const reportingOperationLabels =
      screen.getAllByText(/Reporting Operation/i);
    expect(reportingOperationLabels.length === 2); // first is the from the Registration Purpose field, second is a section header
    // reporting activities
    expect(screen.getByText(/Reporting Activities/i)).toBeVisible();
    expect(screen.getByText(/General stationary combustion/i)).toBeVisible();
  });

  it("should render the form with the correct form for an EIO when formData is provided", async () => {
    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        RegistrationPurposes.ELECTRICITY_IMPORT_OPERATION,
        OperationStatus.REGISTERED,
      );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={{
          name: "Operation 3",
          type: "Electricity Import Operation",
          registration_purpose: "Electricity Import Operation",
        }}
        schema={createdFormSchema}
        operationId={operationId}
        eioSchema={createdFormSchema}
        generalSchema={testSchema}
        uiSchema={uiSchema}
      />,
    );
    //name
    expect(screen.getByText(/Operation 3/i)).toBeVisible();
    // type and purpose
    expect(screen.getAllByText(/Electricity Import Operation/i)).toHaveLength(
      2,
    );
    // primary naics code
    expect(screen.queryByText(/naics/i)).not.toBeInTheDocument();

    // registration info & purpose
    expect(
      screen.getByText(
        /The purpose of this registration is to register as a:/i,
      ),
    ).toBeVisible();
  });

  it("should enable editing when the Edit button is clicked", async () => {
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={formData}
        schema={testSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchema}
        uiSchema={uiSchema}
      />,
    );

    expect(screen.getByRole("button", { name: "Edit" })).toBeVisible();

    await act(async () => {
      // Click the Edit button
      screen.getByRole("button", { name: "Edit" }).click();
    });

    // Expect the Edit button to be disabled
    expect(screen.queryByRole("button", { name: "Edit" })).toBeNull();
  });

  it("should edit and save the form", async () => {
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={formData}
        schema={testSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchema}
        uiSchema={uiSchema}
      />,
    );

    await act(async () => {
      // Click the Edit button
      screen.getByRole("button", { name: "Edit" }).click();
    });

    // Fill out the form
    const nameInput = screen.getByLabelText(/Operation Name/i);

    expect(nameInput).toHaveValue("Operation 3");

    await act(async () => {
      fireEvent.change(nameInput, { target: { value: "Operation 4" } });
    });

    actionHandler.mockResolvedValueOnce(formData);

    // Click the Save button
    await act(async () => {
      screen.getByRole("button", { name: /save/i }).click();
    });

    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operations/${operationId}`,
      "POST",
      `/operations/${operationId}`,
      expect.toSatisfy((submittedFormData) => {
        expect(Object.fromEntries(submittedFormData.body).payload).toEqual(
          JSON.stringify({
            name: "Operation 4",
            type: "Single Facility Operation",
          }),
        );
        return true;
      }),
    );

    // Expect the form to be submitted
    expect(screen.getByText(/Operation 4/i)).toBeVisible();
  });

  it("should edit and save opt-in operation details in the form", async () => {
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={optInFormData}
        schema={testSchemaWithOpt}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchemaWithOpt}
        uiSchema={uiSchema}
      />,
    );

    await act(async () => {
      // Click the Edit button
      screen.getByRole("button", { name: "Edit" }).click();
    });

    actionHandler.mockResolvedValueOnce(optInFormData);

    await act(async () => {
      // Grab all radio buttons
      const allNoRadioButtons: HTMLInputElement[] = screen.getAllByRole(
        "radio",
        {
          name: /no/i,
        },
      );

      // Change all to no
      allNoRadioButtons.forEach((radioBtn) => {
        radioBtn.click();
      });
      allNoRadioButtons.forEach((radioBtn) => {
        expect(radioBtn).toBeChecked();
      });

      // Click the Save button
      screen.getByRole("button", { name: /save/i }).click();
    });

    expect(actionHandler).toHaveBeenCalledTimes(2);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operations/${operationId}/registration/opted-in-operation-detail`,
      "PUT",
      `/operations/${operationId}`,
      {
        body: JSON.stringify({
          meets_section_3_emissions_requirements: false,
          meets_electricity_import_operation_criteria: false,
          meets_entire_operation_requirements: false,
          meets_section_6_emissions_requirements: false,
          meets_naics_code_11_22_562_classification_requirements: false,
          meets_producing_gger_schedule_a1_regulated_product: false,
          meets_reporting_and_regulated_obligations: false,
          meets_notification_to_director_on_criteria_change: false,
        }),
      },
    );

    // Expect the form to contain no for each opt in criteria
    await act(async () => {
      const allNoText = screen.getAllByText(/no/i);

      allNoText.forEach((radioValue) => {
        expect(radioValue).toHaveTextContent(/no/i);
      });
    });
  });

  it("should render the form in read-only mode and not show Edit/Save button if the user is not an industry_user_admin", async () => {
    useSessionRole.mockReturnValue("cas_admin");
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={formData}
        schema={testSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchema}
        uiSchema={uiSchema}
      />,
    );

    // There is no textbox element in the form
    expect(screen.queryByRole("textbox")).not.toBeInTheDocument();

    expect(
      screen.queryByRole("button", { name: "Edit" }),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByRole("button", { name: /save/i }),
    ).not.toBeInTheDocument();
    // still show the back button
    expect(screen.getByRole("button", { name: "Back" })).toBeVisible();
  });

  it("should render the opt-in information if purpose is opt-in", async () => {
    getOperationWithDocuments.mockResolvedValueOnce(optInFormData);
    const uiSchema = await createAdministrationOperationInformationUiSchema();

    render(
      <OperationInformationForm
        formData={optInFormData}
        schema={testSchemaWithOpt}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchemaWithOpt}
        uiSchema={uiSchema}
      />,
    );

    expect(screen.getByText(/Operation 5/i)).toBeVisible();
    // Questions - 1 (borrowed from operations form tests)
    const meetsSection3EmissionsRequirementsView = screen.getByText(
      /does this operation have emissions that are attributable for the purposes of section 3 of \?/i,
    );
    within(meetsSection3EmissionsRequirementsView).getByRole("link", {
      name: /the act/i,
    });
    expect(
      screen.getAllByRole("link", {
        name: /the act/i,
      })[0],
    ).toHaveAttribute(
      "href",
      "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/14029_01",
    );

    // Questions - 2
    expect(
      screen.getByText(/is this operation an electricity import operation\?/i),
    ).toBeVisible();

    // Questions - 3
    expect(
      screen.getByText(
        /designation as an opt-in can only be granted to an entire operation \(i\.e\. not a part or certain segment of an operation\)\. do you confirm that the operation applying for this designation is an entire operation\?/i,
      ),
    ).toBeVisible();

    // Questions - 4
    const meetsSection6EmissionsRequirementsView = screen.getByText(
      /does this operation have emissions that are attributable for the purposes of section 6 of \?/i,
    );

    within(meetsSection6EmissionsRequirementsView).getByRole("link", {
      name: /the act/i,
    });
    expect(
      screen.getAllByRole("link", {
        name: /the act/i,
      })[1],
    ).toHaveAttribute(
      "href",
      "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/14029_01",
    );

    // Questions - 5
    const meetsNaicsCode1122562ClassificationRequirementsView =
      screen.getByText(
        /is this operation’s primary economic activity classified by the following/i,
      );

    within(meetsNaicsCode1122562ClassificationRequirementsView).getByRole(
      "link",
      {
        name: /naics code - 11, 22, or 562\?/i,
      },
    );

    expect(
      screen.getByRole("link", {
        name: /naics code - 11, 22, or 562\?/i,
      }),
    ).toHaveAttribute(
      "href",
      "https://www.statcan.gc.ca/en/subjects/standard/naics/2022/v1/index",
    );

    // Questions - 6
    const meetsProducingGgerScheduleA1RegulatedProductView = screen.getByText(
      /does this operation produce a regulated product listed in table 2 of schedule a\.1 of \?/i,
    );
    within(meetsProducingGgerScheduleA1RegulatedProductView).getByRole("link", {
      name: /the ggerr/i,
    });

    expect(
      screen.getByRole("link", {
        name: /the ggerr/i,
      }),
    ).toHaveAttribute(
      "href",
      "https://www.bclaws.gov.bc.ca/civix/document/id/lc/statreg/249_2015",
    );

    // Questions - 7
    const meetsReportingAndRegulatedObligationsView = screen.getByText(
      /is this operation capable of fulfilling the obligations of a reporting operation and a regulated operation under and the regulations\?/i,
    );
    within(meetsReportingAndRegulatedObligationsView).getByRole("link", {
      name: /the act/i,
    });
    expect(
      screen.getAllByRole("link", {
        name: /the act/i,
      })[2],
    ).toHaveAttribute(
      "href",
      "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/14029_01",
    );

    // Questions - 8
    expect(
      screen.getByText(
        /will the operator notify the director as soon as possible if this operation ceases to meet any of the criteria for the designation of the operation as a reporting operation and a regulated operation\?/i,
      ),
    );
  });

  it("should show a required error on every unanswered opt-in question", async () => {
    useSessionRole.mockReturnValue("industry_user_admin");
    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        RegistrationPurposes.OPTED_IN_OPERATION,
        OperationStatus.REGISTERED,
      );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        // @ts-expect-error - opted_in_operation type is not important here
        formData={{ ...optInFormData, opted_in_operation: {} }}
        schema={createdFormSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={createdFormSchema}
        uiSchema={uiSchema}
      />,
    );

    await userEvent.click(screen.getByRole("button", { name: "Edit" }));
    await userEvent.click(screen.getByRole("button", { name: /save/i }));
    expect(screen.getAllByText("This field is required")).toHaveLength(8);
  });

  it("should restore the saved operation type when the purpose changes away from EIO", async () => {
    useSessionRole.mockReturnValue("industry_user_admin");
    vi.mocked(getRegistrationPurposes).mockResolvedValue([
      ...registrationPurposesMock,
      RegistrationPurposes.ELECTRICITY_IMPORT_OPERATION,
    ]);
    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        RegistrationPurposes.REPORTING_OPERATION,
        OperationStatus.REGISTERED,
      );
    const eioSchema = await createAdministrationOperationInformationSchema(
      RegistrationPurposes.ELECTRICITY_IMPORT_OPERATION,
      OperationStatus.REGISTERED,
    );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    const { container } = render(
      <OperationInformationForm
        formData={{
          name: "Operation 3",
          type: "Single Facility Operation",
          registration_purpose: RegistrationPurposes.REPORTING_OPERATION,
        }}
        schema={createdFormSchema}
        operationId={operationId}
        eioSchema={eioSchema}
        generalSchema={createdFormSchema}
        uiSchema={uiSchema}
      />,
    );

    await userEvent.click(screen.getByRole("button", { name: "Edit" }));

    const selectPurpose = async (purpose: string) => {
      const purposeInput = container.querySelector(
        "#root_section3_registration_purpose",
      ) as HTMLElement;
      await userEvent.click(purposeInput);
      await userEvent.click(
        await screen.findByRole("option", { name: purpose }),
      );
      await userEvent.click(
        screen.getByRole("button", { name: /change registration purpose/i }),
      );
    };

    const operationType = () => container.querySelector("#root_section1_type");

    await selectPurpose(RegistrationPurposes.ELECTRICITY_IMPORT_OPERATION);
    expect(operationType()).toHaveValue("Electricity Import Operation");
    await selectPurpose(RegistrationPurposes.OPTED_IN_OPERATION);
    expect(operationType()).toHaveValue("Single Facility Operation");
  }, 15000);

  it("should use formContext to correctly render BORO ID and BCGHG ID widgets", async () => {
    useSessionRole.mockReturnValue(FrontEndRoles.CAS_DIRECTOR);
    const uiSchema = await createAdministrationOperationInformationUiSchema();

    render(
      <OperationInformationForm
        formData={{
          ...formData,
          registration_purpose: RegistrationPurposes.OBPS_REGULATED_OPERATION,
          status: OperationStatus.REGISTERED,
        }}
        schema={{
          type: "object",
          properties: {
            section1: {
              title: "Section 1",
              type: "object",
              properties: {
                bc_obps_regulated_operation: {
                  type: "string",
                  title: "BORO ID",
                },
                bcghg_id: {
                  type: "string",
                  title: "BCGHGID",
                },
              },
            },
          },
        }}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={{
          type: "object",
          properties: {
            section1: {
              title: "Section 1",
              type: "object",
              properties: {
                bc_obps_regulated_operation: {
                  type: "string",
                  title: "BORO ID",
                },
                bcghg_id: {
                  type: "string",
                  title: "BCGHGID",
                },
              },
            },
          },
        }}
        uiSchema={uiSchema}
      />,
    );

    expect(
      screen.getByRole("button", { name: `＋ Issue BORO ID` }),
    ).toBeVisible();
    expect(
      screen.getByRole("button", { name: `＋ Issue BCGHG ID` }),
    ).toBeVisible();
  });

  it("should not allow non-directors to issue BORO and BCGHG IDs", async () => {
    for (const appRole of ["cas_admin", "cas_analyst", "cas_view_only"]) {
      useSessionRole.mockReturnValue(appRole);
      const uiSchema = await createAdministrationOperationInformationUiSchema();

      const { unmount } = render(
        <OperationInformationForm
          eioSchema={testSchema}
          uiSchema={uiSchema}
          generalSchema={{
            type: "object",
            properties: {
              section1: {
                title: "Section 1",
                type: "object",
                properties: {
                  bc_obps_regulated_operation: {
                    type: "string",
                    title: "BORO ID",
                  },
                  bcghg_id: {
                    type: "string",
                    title: "BCGHGID",
                  },
                },
              },
            },
          }}
          formData={{ ...formData, status: OperationStatus.REGISTERED }}
          schema={{
            type: "object",
            properties: {
              section1: {
                title: "Section 1",
                type: "object",
                properties: {
                  bc_obps_regulated_operation: {
                    type: "string",
                    title: "BORO ID",
                  },
                  bcghg_id: {
                    type: "string",
                    title: "BCGHGID",
                  },
                },
              },
            },
          }}
          operationId={operationId}
        />,
      );

      expect(
        screen.queryByRole("button", { name: `＋ Issue BORO ID` }),
      ).not.toBeInTheDocument();
      expect(
        screen.queryByRole("button", { name: `＋ Issue BCGHG ID` }),
      ).not.toBeInTheDocument();
      unmount();
    }
  });

  it("should render the new entrant application information if purpose is new entrant", async () => {
    getOperationWithDocuments.mockResolvedValueOnce(newEntrantFormData);
    const modifiedSchema = await createAdministrationOperationInformationSchema(
      newEntrantFormData.registration_purpose,
      OperationStatus.REGISTERED,
    );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    const { container } = render(
      <OperationInformationForm
        uiSchema={uiSchema}
        eioSchema={testSchema}
        generalSchema={modifiedSchema}
        formData={newEntrantFormData}
        schema={modifiedSchema}
        operationId={operationId}
      />,
    );
    expect(
      screen.getByRole("heading", {
        name: /registration information/i,
      }),
    ).toBeVisible();
    expect(
      screen.getByText(
        /The purpose of this registration is to register as a:/i,
      ),
    ).toBeVisible();
    expect(
      container.querySelector("#root_section3_registration_purpose"),
    ).toHaveTextContent("New Entrant Operation");
    expect(
      container.querySelector("#root_section3_new_entrant_preface"),
    ).toHaveTextContent("New Entrant Operation");
    expect(
      screen.getByText(/new entrant application and statutory declaration/i),
    ).toBeVisible();
    expect(screen.getByText("newEntrantApp.pdf")).toBeVisible();
    expect(
      screen.getByRole("button", {
        name: /preview/i,
      }),
    ).toBeVisible();
  });

  it("should edit and save the new entrant application form", async () => {
    useSessionRole.mockReturnValue(FrontEndRoles.INDUSTRY_USER_ADMIN);
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    const testSchemaWithNewEntrant: RJSFSchema = {
      type: "object",
      properties: {
        section1: {
          title: "Section 1",
          type: "object",
          properties: {
            name: {
              type: "string",
              title: "Operation Name",
            },
          },
        },
        section2: {
          title: "Section 2",
          type: "object",
          properties: {
            type: {
              type: "string",
              title: "Operation Type",
            },
          },
        },
        section3: {
          title: "Registration Information",
          type: "object",
          properties: {
            registration_purpose: {
              type: "string",
              enum: ["New Entrant Operation"],
            },
            new_entrant_preface: {
              type: "string",
            },
            new_entrant_application: {
              type: "string",
              title: "New Entrant Application and Statutory Declaration",
            },
          },
        },
      },
    };
    getOperationWithDocuments.mockResolvedValueOnce(newEntrantFormData);

    render(
      <OperationInformationForm
        eioSchema={testSchema}
        generalSchema={testSchemaWithNewEntrant}
        formData={newEntrantFormData}
        schema={testSchemaWithNewEntrant}
        operationId={operationId}
        uiSchema={uiSchema}
      />,
    );
    await userEvent.click(screen.getByRole("button", { name: "Edit" }));

    const mockFile = new File(["test"], "mock_file.pdf", {
      type: "application/pdf",
    });
    const newEntrantApplicationDocument = screen.getByLabelText(
      /new entrant application and statutory declaration/i,
    );
    await userEvent.upload(newEntrantApplicationDocument, mockFile);
    expect(
      screen.getByText(
        "Uploading. You may continue to the next page while the file is being scanned for security.",
      ),
    ).toBeVisible();
    expect(screen.getByRole("listitem")).toHaveAttribute(
      "data-name",
      "mock_file.pdf",
    );
    const saveButton = screen.getByRole("button", {
      name: /save/i,
    });

    actionHandler.mockResolvedValueOnce(newEntrantFormData);

    await userEvent.click(saveButton);
    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operations/${operationId}`,
      "POST",
      `/operations/${operationId}`,
      {
        body: expect.toSatisfy((submittedFormData) => {
          expect(Object.fromEntries(submittedFormData)).toEqual({
            payload: JSON.stringify({
              name: "Operation 5",
              type: "Single Facility Operation",
              registration_purpose: "New Entrant Operation",
              new_entrant_application:
                '{"name":"mock_file.pdf","status":"Unscanned"}',
            }),
            new_entrant_application: mockFile,
          });
          return true;
        }),
      },
    );
  });

  it("should not allow external users to remove their operation rep", async () => {
    useSessionRole.mockReturnValue(FrontEndRoles.INDUSTRY_USER_ADMIN);

    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        formData.registration_purpose,
        OperationStatus.REGISTERED,
      );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        uiSchema={uiSchema}
        eioSchema={testSchema}
        generalSchema={createdFormSchema}
        formData={formData}
        schema={createdFormSchema}
        operationId={operationId}
      />,
    );
    await userEvent.click(screen.getByRole("button", { name: "Edit" }));
    const cancelChipIcon = screen.getAllByTestId("CancelIcon");
    await userEvent.click(cancelChipIcon[2]); // 0-1 are activities
    expect(screen.queryByText(/ivy/i)).not.toBeInTheDocument();

    const saveButton = screen.getByRole("button", {
      name: /save/i,
    });
    await userEvent.click(saveButton);
    expect(actionHandler).toHaveBeenCalledTimes(0);
    expect(screen.getByText(/Select at least one option/i)).toBeVisible();
  });

  it(
    "should allow external users to replace their operation rep",
    { timeout: 100000 },
    async () => {
      const testFormData = {
        name: "Operation 3",
        type: "Single Facility Operation",
        naics_code_id: 1,
        secondary_naics_code_id: 2,
        activities: [1, 2],
        registration_purpose: RegistrationPurposes.REPORTING_OPERATION,
        regulated_products: [1],
        operation_representatives: [1],
        boundary_map: JSON.stringify({
          id: 1,
          name: "testboundary.pdf",
          status: "Clean",
        }),
        process_flow_diagram: JSON.stringify({
          id: 2,
          name: "processflow.pdf",
          status: "Clean",
        }),
      };
      useSessionRole.mockReturnValue(FrontEndRoles.INDUSTRY_USER_ADMIN);

      const createdFormSchema =
        await createAdministrationOperationInformationSchema(
          testFormData.registration_purpose,
          OperationStatus.REGISTERED,
        );
      const uiSchema = await createAdministrationOperationInformationUiSchema();
      render(
        <OperationInformationForm
          eioSchema={testSchema}
          generalSchema={createdFormSchema}
          formData={testFormData}
          schema={createdFormSchema}
          operationId={operationId}
          uiSchema={uiSchema}
        />,
      );
      await userEvent.click(screen.getByRole("button", { name: "Edit" }));
      const cancelChipIcon = screen.getAllByTestId("CancelIcon");
      await userEvent.click(cancelChipIcon[0]);
      expect(screen.queryByText(/ivy/i)).not.toBeInTheDocument();
      const operationRepresentativesComboBoxInput = screen.getByRole(
        "combobox",
        {
          name: /Operation Representative(s)*/i,
        },
      );

      await userEvent.click(operationRepresentativesComboBoxInput);
      const representativeOption = await screen.getByText(/Jack King/i);
      await userEvent.click(representativeOption);

      actionHandler.mockResolvedValueOnce(testFormData);

      const saveButton = screen.getByRole("button", {
        name: /save/i,
      });
      await userEvent.click(saveButton);
      expect(actionHandler).toHaveBeenCalledTimes(1);
      expect(actionHandler).toHaveBeenCalledWith(
        `registration/operations/${operationId}`,
        "POST",
        `/operations/${operationId}`,
        {
          body: expect.toSatisfy((submittedFormData) => {
            expect(Object.fromEntries(submittedFormData)).toEqual({
              payload: JSON.stringify({
                name: "Operation 3",
                type: "Single Facility Operation",
                naics_code_id: 1,
                secondary_naics_code_id: 2,
                process_flow_diagram: JSON.stringify({
                  id: 2,
                  name: "processflow.pdf",
                  status: "Clean",
                }),
                boundary_map: JSON.stringify({
                  id: 1,
                  name: "testboundary.pdf",
                  status: "Clean",
                }),
                operation_has_multiple_operators: false,
                registration_purpose: "Reporting Operation",
                operation_representatives: [2],
                activities: [1, 2],
              }),
            });
            return true;
          }),
        },
      );
    },
  );

  it("should show a note if user navigated to operation from the contacts form", async () => {
    useSessionRole.mockReturnValue(FrontEndRoles.INDUSTRY_USER_ADMIN);
    const mockGet = vi.fn();
    useSearchParams.mockReturnValue({
      get: mockGet,
    });
    mockGet.mockReturnValue("true");
    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        formData.registration_purpose,
        OperationStatus.REGISTERED,
      );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        uiSchema={uiSchema}
        eioSchema={testSchema}
        generalSchema={createdFormSchema}
        formData={{}}
        schema={createdFormSchema}
        operationId={operationId}
      />,
    );
    expect(
      screen.getByText(
        /To remove the current operation representative, please select a new contact to replace them./i,
      ),
    ).toBeVisible();
  });
  it("should show an alert if there are no operation representatives set for the operation", async () => {
    const testFormData = {
      name: "Test Operation",
      type: "Single Facility Operation",
      naics_code_id: 1,
      secondary_naics_code_id: 2,
      activities: [1, 2],
      registration_purpose: RegistrationPurposes.REPORTING_OPERATION,
      regulated_products: [1],
      operation_representatives: [],
      boundary_map: { id: 1, name: "testboundary.pdf", status: "Clean" },
      process_flow_diagram: { id: 2, name: "processflow.pdf", status: "Clean" },
      status: OperationStatus.REGISTERED,
    };
    useSessionRole.mockReturnValue(FrontEndRoles.INDUSTRY_USER_ADMIN);
    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        testFormData.registration_purpose,
        OperationStatus.REGISTERED,
      );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        uiSchema={uiSchema}
        eioSchema={testSchema}
        generalSchema={createdFormSchema}
        formData={{
          ...formData,
          status: OperationStatus.REGISTERED,
        }}
        schema={createdFormSchema}
        operationId={operationId}
      />,
    );
    expect(
      screen.getByText(/Please select an operation representative/i),
    ).toBeVisible();
  });

  it("should not show the missing operation representative alert to internal users", async () => {
    useSessionRole.mockReturnValue(FrontEndRoles.CAS_DIRECTOR);
    const createdFormSchema =
      await createAdministrationOperationInformationSchema(
        formData.registration_purpose,
        OperationStatus.REGISTERED,
      );
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        uiSchema={uiSchema}
        eioSchema={testSchema}
        generalSchema={createdFormSchema}
        formData={{
          ...formData,
          status: OperationStatus.REGISTERED,
        }}
        schema={createdFormSchema}
        operationId={operationId}
      />,
    );
    expect(
      screen.queryByText(/Please select an operation representative/i),
    ).not.toBeInTheDocument();
  });

  it("displays the operation representative error with a link to Contacts", async () => {
    useSessionRole.mockReturnValue(FrontEndRoles.INDUSTRY_USER_ADMIN);
    const errorMessage =
      "The contact Bart Banker - incomplete address is missing address information. Please return to Contacts and fill in their address information before assigning them as an Operation Representative here.";
    actionHandler.mockResolvedValueOnce({
      error: errorMessage,
      validation: {
        message: errorMessage,
        errors: [
          {
            key: "user_error",
            error: {
              severity: "Error",
              message: errorMessage,
            },
          },
        ],
      },
    });
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={formData}
        schema={testSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchema}
        uiSchema={uiSchema}
      />,
    );
    await userEvent.click(screen.getByRole("button", { name: "Edit" }));
    const nameInput = screen.getByLabelText(/Operation Name/i);
    fireEvent.change(nameInput, { target: { value: "Operation 4" } });
    await userEvent.click(screen.getByRole("button", { name: /save/i }));
    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operations/${operationId}`,
      "POST",
      `/operations/${operationId}`,
      expect.anything(),
    );
    expect(await screen.findByText(/The contact Bart Banker/i)).toBeVisible();
    const contactsLink = screen.getByRole("link", { name: "Contacts" });
    expect(contactsLink).toBeVisible();
    expect(contactsLink).toHaveAttribute("href", "/contacts");
  });

  it("displays an error message when the update request fails", async () => {
    const errorMessage = "Unable to update operation information.";
    actionHandler.mockResolvedValueOnce({
      error: errorMessage,
    });
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={formData}
        schema={testSchema}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchema}
        uiSchema={uiSchema}
      />,
    );
    await userEvent.click(screen.getByRole("button", { name: "Edit" }));
    const nameInput = screen.getByLabelText(/Operation Name/i);
    fireEvent.change(nameInput, { target: { value: "Operation 4" } });
    await userEvent.click(screen.getByRole("button", { name: /save/i }));
    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operations/${operationId}`,
      "POST",
      `/operations/${operationId}`,
      expect.anything(),
    );
    expect(await screen.findByText(errorMessage)).toBeVisible();
  });

  it("displays an error message when updating opted-in operation details fails", async () => {
    const errorMessage = "Unable to update opted-in operation details.";
    actionHandler.mockResolvedValueOnce(optInFormData).mockResolvedValueOnce({
      error: errorMessage,
    });
    const uiSchema = await createAdministrationOperationInformationUiSchema();
    render(
      <OperationInformationForm
        formData={optInFormData}
        schema={testSchemaWithOpt}
        operationId={operationId}
        eioSchema={testSchema}
        generalSchema={testSchemaWithOpt}
        uiSchema={uiSchema}
      />,
    );
    await userEvent.click(screen.getByRole("button", { name: "Edit" }));
    await userEvent.click(
      screen.getByRole("button", {
        name: /save/i,
      }),
    );
    expect(actionHandler).toHaveBeenCalledTimes(2);
    expect(actionHandler).toHaveBeenNthCalledWith(
      2,
      `registration/operations/${operationId}/registration/opted-in-operation-detail`,
      "PUT",
      `/operations/${operationId}`,
      expect.anything(),
    );
    expect(await screen.findByText(errorMessage)).toBeVisible();
  });
});
