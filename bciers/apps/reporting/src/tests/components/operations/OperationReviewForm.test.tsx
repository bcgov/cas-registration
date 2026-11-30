import {
  render,
  screen,
  waitFor,
  fireEvent,
  act,
  within,
} from "@testing-library/react";
import { userEvent } from "@testing-library/user-event";
import type { MockedFunction } from "vitest";
import { describe, expect, it, beforeEach, vi } from "vitest";
import { actionHandler, useRouter } from "@bciers/testConfig/mocks";
import OperationReviewForm from "@reporting/src/app/components/operations/OperationReviewForm";
import { buildOperationReviewSchema } from "@reporting/src/data/jsonSchema/operations";
import { dummyNavigationInformation } from "@reporting/src/tests/components/taskList/utils";
import { getUpdatedReportOperationDetails } from "@reporting/src/app/utils/getUpdatedReportOperationDetails";
import { getNavigationInformation } from "@reporting/src/app/components/taskList/navigationInformation";

vi.mock("@reporting/src/app/utils/getUpdatedReportOperationDetails", () => ({
  getUpdatedReportOperationDetails: vi.fn(),
}));

vi.mock("@reporting/src/app/components/taskList/navigationInformation", () => ({
  getNavigationInformation: vi.fn(),
}));

const mockUseRouter = useRouter as MockedFunction<typeof useRouter>;
const mockActionHandler = actionHandler as MockedFunction<typeof actionHandler>;
const mockGetUpdatedReportOperationDetails =
  getUpdatedReportOperationDetails as MockedFunction<
    typeof getUpdatedReportOperationDetails
  >;
const mockGetNavigationInformation = getNavigationInformation as MockedFunction<
  typeof getNavigationInformation
>;

const formData = {
  operator_legal_name: "Bravo Technologies - has partner operator",
  operator_trade_name: "Bravo Technologies",
  operation_name: "Banana LFO - Registered",
  operation_type: "Linear Facility Operation",
  registration_purpose: "Test Purpose",
  naics_code: "486210 - Pipeline Transportation of Natural Gas",
  operation_bcghgid: "23219990004",
  bc_obps_regulated_operation_id: "24-0015",
  activities: [1],
  regulated_products: [1],
  operation_representative_name: [69, 70],
  operation_report_type: "Simple Report",
};

const activities = [
  {
    id: 1,
    name: "Activity 1",
    applicable_to: "sfo",
    regulated_name: "Activity 1 Reg",
  },
  {
    id: 2,
    name: "Activity 2",
    applicable_to: "sfo",
    regulated_name: "Activity 2 Reg",
  },
];

const regulatedProducts = [
  {
    id: 1,
    name: "Product 1",
    unit: "BCRCT",
    is_regulated: true,
    valid_from: "2023-01-01",
    valid_to: "2099-01-01",
  },
  {
    id: 2,
    name: "Product 2",
    unit: "Tonne cement equivalent",
    is_regulated: true,
    valid_from: "2023-01-01",
    valid_to: "2099-01-01",
  },
];

const allRepresentatives = [
  { id: 69, representative_name: "Bill Blue", selected_for_report: true },
  { id: 70, representative_name: "Bob Brown", selected_for_report: true },
];

const reportType = "Simple Report";
const schema = buildOperationReviewSchema(
  formData,
  2024,
  activities,
  regulatedProducts,
  allRepresentatives,
  reportType,
  true,
  true,
  true,
  false, // isSyncAllowed
);

describe("OperationReviewForm Component", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockActionHandler.mockReset();

    mockUseRouter.mockReturnValue({
      push: vi.fn(),
      refresh: vi.fn(),
      back: vi.fn(),
      forward: vi.fn(),
      replace: vi.fn(),
      prefetch: vi.fn(),
      bfcacheId: "",
    });

    mockActionHandler.mockResolvedValue(true); // Mock successful action handler
  });

  const renderForm = () => {
    render(
      <OperationReviewForm
        formData={formData}
        version_id={1}
        navigationInformation={dummyNavigationInformation}
        schema={schema}
        allActivities={[]}
        allRegulatedProducts={[]}
        reportType={reportType}
        reportingYear={2024}
        facilityId={`1234`}
        allRepresentatives={allRepresentatives}
        isSyncAllowed={false}
        reportedProductIds={[]}
        reportedActivityIds={[]}
      />,
    );
  };

  const renderFormWithReportedData = ({
    reportedProductIds = [],
    reportedActivityIds = [],
    operationType = "Single Facility Operation",
  }: {
    reportedProductIds?: number[];
    reportedActivityIds?: number[];
    operationType?: string;
  }) => {
    const productFormData = {
      ...formData,
      operation_type: operationType,
      operation_report_type: "Annual Report",
      activities: [1, 2],
      regulated_products: [1, 2],
    };
    render(
      <OperationReviewForm
        formData={productFormData}
        version_id={1}
        navigationInformation={dummyNavigationInformation}
        schema={buildOperationReviewSchema(
          productFormData,
          2024,
          activities,
          regulatedProducts,
          allRepresentatives,
          reportType,
          true,
          true,
          true,
          false,
        )}
        allActivities={activities}
        allRegulatedProducts={regulatedProducts}
        reportType={reportType}
        reportingYear={2024}
        facilityId={`1234`}
        allRepresentatives={allRepresentatives}
        isSyncAllowed={false}
        reportedProductIds={reportedProductIds}
        reportedActivityIds={reportedActivityIds}
      />,
    );
  };

  const productChip = (name: string) => screen.queryByRole("button", { name });
  const activityChip = productChip;

  const removeFirstRegulatedProduct = async () => {
    await userEvent.click(
      within(productChip("Product 1") as HTMLElement).getByTestId("CancelIcon"),
    );
  };

  const productRemovalText = /Are you sure you want to remove/i;

  it.each(["Single Facility Operation", "Linear Facilities Operation"])(
    "shows the product removal modal when removing a product with reported data (%s)",
    async (operationType) => {
      renderFormWithReportedData({ reportedProductIds: [1], operationType });

      await removeFirstRegulatedProduct();

      expect(await screen.findByText(productRemovalText)).toBeVisible();
      expect(screen.getByRole("dialog")).toHaveTextContent(
        "Are you sure you want to remove Product 1? If you proceed, any data entered for this product will be removed from this report.",
      );
    },
  );

  it("keeps the product selected when product removal is cancelled", async () => {
    renderFormWithReportedData({ reportedProductIds: [1] });

    await removeFirstRegulatedProduct();
    expect(await screen.findByText(productRemovalText)).toBeVisible();

    fireEvent.click(screen.getByRole("button", { name: "Cancel" }));

    await waitFor(() => {
      expect(screen.queryByText(productRemovalText)).not.toBeInTheDocument();
    });
    expect(productChip("Product 1")).toBeVisible();
  });

  it("removes the product and saves the new list when removal is confirmed", async () => {
    renderFormWithReportedData({ reportedProductIds: [1] });

    await removeFirstRegulatedProduct();
    expect(await screen.findByText(productRemovalText)).toBeVisible();

    fireEvent.click(screen.getByRole("button", { name: "Remove product" }));

    await waitFor(() => {
      expect(screen.queryByText(productRemovalText)).not.toBeInTheDocument();
    });
    expect(productChip("Product 1")).not.toBeInTheDocument();

    fireEvent.click(screen.getByText(/Save & Continue/i));

    await waitFor(() => {
      expect(mockActionHandler).toHaveBeenCalledTimes(1);
    });
    const body = JSON.parse(mockActionHandler.mock.calls[0][3]?.body as string);
    expect(body.regulated_products).toEqual([2]);
  });

  it("does not show the product removal modal when the product has no reported data", async () => {
    renderFormWithReportedData({ reportedProductIds: [2] });

    await removeFirstRegulatedProduct();

    await waitFor(() => {
      expect(productChip("Product 1")).not.toBeInTheDocument();
    });
    expect(screen.queryByText(productRemovalText)).not.toBeInTheDocument();
  });

  const removeFirstActivity = async () => {
    await userEvent.click(
      within(activityChip("Activity 1") as HTMLElement).getByTestId(
        "CancelIcon",
      ),
    );
  };

  const activityRemovalText = /Are you sure you want to remove this activity/i;

  it.each(["Single Facility Operation", "Linear Facilities Operation"])(
    "shows the activity removal modal when removing an activity with reported data (%s)",
    async (operationType) => {
      renderFormWithReportedData({ reportedActivityIds: [1], operationType });

      await removeFirstActivity();

      expect(await screen.findByText(activityRemovalText)).toBeVisible();
      expect(screen.getByRole("dialog")).toHaveTextContent(
        "Are you sure you want to remove this activity? If you proceed, any data entered for this activity will be removed from this report.",
      );
    },
  );

  it("keeps the activity selected when activity removal is cancelled", async () => {
    renderFormWithReportedData({ reportedActivityIds: [1] });

    await removeFirstActivity();
    expect(await screen.findByText(activityRemovalText)).toBeVisible();

    fireEvent.click(screen.getByRole("button", { name: "Cancel" }));

    await waitFor(() => {
      expect(screen.queryByText(activityRemovalText)).not.toBeInTheDocument();
    });
    expect(activityChip("Activity 1")).toBeVisible();
  });

  it("removes the activity and saves the new list when removal is confirmed", async () => {
    renderFormWithReportedData({ reportedActivityIds: [1] });

    await removeFirstActivity();
    expect(await screen.findByText(activityRemovalText)).toBeVisible();

    fireEvent.click(screen.getByRole("button", { name: "Remove activity" }));

    await waitFor(() => {
      expect(screen.queryByText(activityRemovalText)).not.toBeInTheDocument();
    });
    expect(activityChip("Activity 1")).not.toBeInTheDocument();

    fireEvent.click(screen.getByText(/Save & Continue/i));

    await waitFor(() => {
      expect(mockActionHandler).toHaveBeenCalledTimes(1);
    });
    const body = JSON.parse(mockActionHandler.mock.calls[0][3]?.body as string);
    expect(body.activities).toEqual([2]);
  });

  it("does not show the activity removal modal when the activity has no reported data", async () => {
    renderFormWithReportedData({ reportedActivityIds: [2] });

    await removeFirstActivity();

    await waitFor(() => {
      expect(activityChip("Activity 1")).not.toBeInTheDocument();
    });
    expect(screen.queryByText(activityRemovalText)).not.toBeInTheDocument();
  });

  it("renders the form with the correct content", async () => {
    renderForm();

    await waitFor(() => {
      expect(screen.getByText("Review Operation Information")).toBeVisible();
      expect(
        screen.getByText(
          "Please ensure this information was accurate for Dec 31st, 2024",
        ),
      ).toBeVisible();
    });

    expect(screen.getByText(/Back to All Reports/i)).toBeVisible();
    expect(screen.getByText(/Save & Continue/i)).toBeVisible();

    // NAICS code field renders as disabled with the correct value
    expect(screen.getByText("NAICS code")).toBeVisible();
    const naicsInput = screen.getByDisplayValue(
      "486210 - Pipeline Transportation of Natural Gas",
    );
    expect(naicsInput).toBeDisabled();
  });

  it(
    "submits the form and navigates to the next page",
    {
      timeout: 10000,
    },
    async () => {
      const { push } = useRouter();

      renderForm();

      // Simulate form submission
      fireEvent.click(screen.getByText(/Save & Continue/i));

      await waitFor(() => {
        expect(mockActionHandler).toHaveBeenCalledWith(
          expect.stringContaining(
            "reporting/report-version/1/report-operation",
          ),
          expect.any(String),
          expect.any(String),
          expect.objectContaining({ body: expect.any(String) }),
        );
        expect(push).toHaveBeenCalledWith("continue");
      });
    },
  );

  it("displays an error message when the request fails", async () => {
    const errorMessage = "Unable to complete the request.";

    mockActionHandler.mockResolvedValueOnce({
      error: errorMessage,
    });

    renderForm();

    fireEvent.click(screen.getByText(/Save & Continue/i));

    expect(await screen.findByText(errorMessage)).toBeVisible();

    expect(mockActionHandler).toHaveBeenCalledTimes(1);
    expect(mockActionHandler).toHaveBeenCalledWith(
      "reporting/report-version/1/report-operation",
      "POST",
      "reporting/report-version/1/review-operation-information",
      expect.anything(),
    );

    const { push } = useRouter();
    expect(push).not.toHaveBeenCalled();
  });

  it("displays helper text for Simple Report", async () => {
    renderForm();

    await waitFor(() => {
      expect(
        screen.getByText(
          /Simple Reports are submitted by reporting operations/i,
          { exact: false },
        ),
      ).toBeInTheDocument();
    });
  });

  it("shows modal when switching report type and switches report type when accepting", async () => {
    mockActionHandler.mockResolvedValue(1234);
    const { push } = useRouter();

    renderForm();

    // Use data-testid to target the specific report type field
    const reportTypeField = screen.getByTestId("root_operation_report_type");
    const reportTypeSelect = reportTypeField.querySelector(
      'input[role="combobox"]',
    ) as HTMLElement;

    // Open the dropdown
    act(() => {
      reportTypeSelect.focus();
      fireEvent.mouseDown(reportTypeSelect);
    });

    // Wait for options to appear
    await waitFor(() => {
      const option = screen.getByRole("option", { name: "Annual Report" });
      expect(option).toBeVisible();
    });

    // Click on Annual Report option
    const annualReportOption = screen.getByRole("option", {
      name: "Annual Report",
    });
    await userEvent.click(annualReportOption);

    // Ensure the modal has been triggered by checking for its visibility.
    await waitFor(() => {
      expect(
        screen.getByText(/Are you sure you want to change your report type/i, {
          exact: false,
        }),
      ).toBeVisible();
    });

    expect(screen.getByText(/Confirmation/i)).toBeVisible();

    fireEvent.click(
      screen.getByRole("button", { name: /Change report type/i }),
    );

    await waitFor(() => {
      expect(push).toHaveBeenCalledWith(
        `/reports/1234/review-operation-information`,
      );
    });
  });

  it("shows modal when switching report type and reverts report type when clicking cancel", async () => {
    renderForm();

    // Use data-testid to target the specific report type field
    const reportTypeField = screen.getByTestId("root_operation_report_type");
    const reportTypeSelect = reportTypeField.querySelector(
      'input[role="combobox"]',
    ) as HTMLElement;

    // Open the dropdown
    act(() => {
      reportTypeSelect.focus();
      fireEvent.mouseDown(reportTypeSelect);
    });

    // Wait for options to appear
    await waitFor(() => {
      const option = screen.getByRole("option", { name: "Annual Report" });
      expect(option).toBeVisible();
    });

    // Click on Annual Report option
    const annualReportOption = screen.getByRole("option", {
      name: "Annual Report",
    });
    await userEvent.click(annualReportOption);

    // Wait for modal to appear
    await waitFor(() => {
      expect(
        screen.getByText(/Are you sure you want to change your report type/i, {
          exact: false,
        }),
      ).toBeVisible();
    });

    fireEvent.click(screen.getByRole("button", { name: "Cancel" }));

    // Wait for the modal to disappear after cancellation
    await waitFor(() => {
      expect(
        screen.queryByText(/Are you sure you want to change your report type/i),
      ).not.toBeInTheDocument(); // Use not.toBeInTheDocument() for checking absence
    });

    const reportTypeFieldAfterCancel = screen.getByTestId(
      "root_operation_report_type",
    );

    const reportTypeSelectAfterCancel =
      reportTypeFieldAfterCancel.querySelector(
        'input[role="combobox"]',
      ) as HTMLInputElement;
    expect(reportTypeSelectAfterCancel).toHaveValue("Simple Report");
  });

  it("shows an error message when no operation representative exists", async () => {
    const formDataWithOperation = {
      ...formData,
      operation_id: "b65a3fbc-c81a-49c0-a43a-67bd3a0b488f",
      operation_name: "Compliance SFO - Obligation not met",
    };

    render(
      <OperationReviewForm
        formData={formDataWithOperation}
        version_id={1}
        navigationInformation={dummyNavigationInformation}
        schema={schema}
        allActivities={[]}
        allRegulatedProducts={[]}
        reportType={reportType}
        reportingYear={2024}
        facilityId="1234"
        allRepresentatives={[]}
        isSyncAllowed={false}
        reportedProductIds={[]}
        reportedActivityIds={[]}
      />,
    );

    expect(await screen.findByText(/Before you can continue/i)).toBeVisible();

    const link = await screen.findByRole("link", {
      name: /add an operation representative for this operation/i,
    });

    expect(link).toHaveAttribute(
      "href",
      expect.stringContaining(
        "/administration/operations/b65a3fbc-c81a-49c0-a43a-67bd3a0b488f",
      ),
    );
    expect(link).toHaveAttribute("target", "_blank");
    expect(link).toHaveAttribute("rel", "noopener noreferrer");
  });

  it("updates hasReps state and clears errors when syncing with representatives", async () => {
    mockGetUpdatedReportOperationDetails.mockResolvedValue({
      report_operation: formData,
      all_representatives: allRepresentatives,
      show_regulated_products: true,
      show_boro_id: true,
      show_activities: true,
    });
    mockGetNavigationInformation.mockResolvedValue(dummyNavigationInformation);

    // Create schema with isSyncAllowed=true to enable sync button
    const schemaWithSync = buildOperationReviewSchema(
      formData,
      2024,
      activities,
      regulatedProducts,
      allRepresentatives,
      reportType,
      true,
      true,
      true,
      true,
    );

    render(
      <OperationReviewForm
        formData={formData}
        version_id={1}
        navigationInformation={dummyNavigationInformation}
        schema={schemaWithSync}
        allActivities={activities}
        allRegulatedProducts={regulatedProducts}
        reportType={reportType}
        reportingYear={2024}
        facilityId={`1234`}
        allRepresentatives={[]}
        isSyncAllowed={true}
        reportedProductIds={[]}
        reportedActivityIds={[]}
      />,
    );

    expect(
      screen.getByText(/Before you can continue,/, { exact: false }),
    ).toBeInTheDocument();

    const syncButton = screen.getByRole("button", {
      name: /Sync latest data from Administration/i,
    });
    act(() => fireEvent.click(syncButton));

    await waitFor(() => {
      expect(
        screen.queryByText(/Before you can continue,/, { exact: false }),
      ).not.toBeInTheDocument();
      expect(
        screen.getByText(/Changes synced successfully/i),
      ).toBeInTheDocument();
    });
  });

  it("shows the synced representatives after the selected representative is renamed", async () => {
    // Renaming Bill Blue to Zack Blue replaces his row (id 69) with a new one (id 71)
    const syncedRepresentatives = [
      { id: 70, representative_name: "Bob Brown", selected_for_report: true },
      { id: 71, representative_name: "Zack Blue", selected_for_report: true },
    ];
    mockGetUpdatedReportOperationDetails.mockResolvedValue({
      report_operation: {
        ...formData,
        operation_representative_name: [70, 71],
      },
      all_representatives: syncedRepresentatives,
      show_regulated_products: true,
      show_boro_id: true,
      show_activities: true,
    });

    // Hold navigation open so a render can happen mid-sync
    let resolveNavigation!: (value: typeof dummyNavigationInformation) => void;
    mockGetNavigationInformation.mockReturnValue(
      new Promise((resolve) => {
        resolveNavigation = resolve;
      }),
    );

    const schemaWithSync = buildOperationReviewSchema(
      formData,
      2024,
      activities,
      regulatedProducts,
      allRepresentatives,
      reportType,
      true,
      true,
      true,
      true,
    );

    render(
      <OperationReviewForm
        formData={formData}
        version_id={1}
        navigationInformation={dummyNavigationInformation}
        schema={schemaWithSync}
        allActivities={activities}
        allRegulatedProducts={regulatedProducts}
        reportType={reportType}
        reportingYear={2024}
        facilityId={`1234`}
        allRepresentatives={allRepresentatives}
        isSyncAllowed={true}
        reportedProductIds={[]}
        reportedActivityIds={[]}
      />,
    );

    expect(screen.getByText("Bill Blue")).toBeVisible();

    act(() =>
      fireEvent.click(
        screen.getByRole("button", {
          name: /Sync latest data from Administration/i,
        }),
      ),
    );

    await waitFor(() => {
      expect(mockGetNavigationInformation).toHaveBeenCalled();
    });
    await act(async () => resolveNavigation(dummyNavigationInformation));

    expect(
      await screen.findByText(/Changes synced successfully/i),
    ).toBeInTheDocument();
    expect(screen.getByText("Zack Blue")).toBeVisible();
    expect(screen.getByText("Bob Brown")).toBeVisible();
    expect(screen.queryByText("Bill Blue")).not.toBeInTheDocument();
  });

  it("does not show sync button and info note when isSyncAllowed is false", async () => {
    render(
      <OperationReviewForm
        formData={formData}
        version_id={1}
        navigationInformation={dummyNavigationInformation}
        schema={schema}
        allActivities={activities}
        allRegulatedProducts={regulatedProducts}
        reportType={reportType}
        reportingYear={2024}
        facilityId={`1234`}
        allRepresentatives={allRepresentatives}
        isSyncAllowed={false}
        reportedProductIds={[]}
        reportedActivityIds={[]}
      />,
    );

    await waitFor(() => {
      expect(
        screen.getByText("Review Operation Information"),
      ).toBeInTheDocument();
    });

    // Verify sync button is not present
    const syncButton = screen.queryByRole("button", {
      name: /Sync latest data from Administration/i,
    });
    expect(syncButton).not.toBeInTheDocument();

    // Verify purpose note (info box) is not present
    expect(
      screen.queryByText(
        /Any edits to operation information made here will only apply to this report/i,
      ),
    ).not.toBeInTheDocument();
  });

  it("shows sync button and info note when isSyncAllowed is true", async () => {
    const schemaWithSync = buildOperationReviewSchema(
      formData,
      2024,
      activities,
      regulatedProducts,
      allRepresentatives,
      reportType,
      true,
      true,
      true,
      true,
    );

    render(
      <OperationReviewForm
        formData={formData}
        version_id={1}
        navigationInformation={dummyNavigationInformation}
        schema={schemaWithSync}
        allActivities={[]}
        allRegulatedProducts={[]}
        reportType={reportType}
        reportingYear={2024}
        facilityId={`1234`}
        allRepresentatives={allRepresentatives}
        isSyncAllowed={true}
        reportedProductIds={[]}
        reportedActivityIds={[]}
      />,
    );

    await waitFor(() => {
      expect(
        screen.getByText("Review Operation Information"),
      ).toBeInTheDocument();
    });

    // Verify sync button is present
    const syncButton = screen.queryByRole("button", {
      name: /Sync latest data from Administration/i,
    });
    expect(syncButton).toBeInTheDocument();

    // Verify purpose note (info box) is present
    expect(
      screen.getByText(
        /Any edits to operation information made here will only apply to this report/i,
      ),
    ).toBeInTheDocument();
  });

  it("displays an error message when the submission request fails", async () => {
    const errorMessage = "Unable to complete the request.";

    mockActionHandler.mockResolvedValueOnce({
      error: errorMessage,
    });

    renderForm();

    const submitButton = screen.getByRole("button", {
      name: /save & continue/i,
    });

    fireEvent.click(submitButton);

    expect(await screen.findByText(errorMessage)).toBeVisible();

    expect(mockActionHandler).toHaveBeenCalledTimes(1);
    expect(mockActionHandler).toHaveBeenCalledWith(
      "reporting/report-version/1/report-operation",
      "POST",
      "reporting/report-version/1/review-operation-information",
      expect.anything(),
    );

    const { push } = useRouter();
    expect(push).not.toHaveBeenCalled();

    expect(
      screen.getByRole("button", {
        name: /save & continue/i,
      }),
    ).toBeEnabled();
  });
});
