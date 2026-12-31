import { act } from "react";
import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import ChangeReviewForm from "@reporting/src/app/components/changeReview/ChangeReviewForm";
import { actionHandler } from "@bciers/testConfig/mocks";
import { HeaderStep } from "@reporting/src/app/components/taskList/types";
import { ReviewChanges } from "@reporting/src/app/components/changeReview/templates/ReviewChanges";
import { ChangeItem } from "@reporting/src/app/components/changeReview/constants/types";

const mockRouterPush = vi.fn();

vi.mock("next/navigation", () => ({
  usePathname: vi.fn(),
  useRouter: () => ({ push: mockRouterPush }),
}));

vi.mock(
  "@reporting/src/app/components/changeReview/templates/ReviewChanges",
  () => ({
    ReviewChanges: vi.fn(() => <div>Mocked ReviewChanges</div>),
  }),
);

vi.mock("@bciers/components/form/MultiStepWrapperWithTaskList", () => ({
  default: ({
    children,
    onSubmit,
    errors,
    isRedirecting,
    noSaveButton,
  }: any) => (
    <div data-testid="multi-step-wrapper">
      {children}
      <button
        onClick={onSubmit}
        data-testid="submit-button"
        disabled={isRedirecting}
      >
        {isRedirecting ? "Saving..." : "Save & Continue"}
      </button>
      {errors}
      {isRedirecting && <div data-testid="redirecting">Redirecting...</div>}
      <div data-testid="no-save-button">{noSaveButton ? "true" : "false"}</div>
    </div>
  ),
}));

vi.mock(
  "@reporting/src/app/components/changeReview/templates/ReasonForChange",
  () => ({
    default: ({ reasonForChange, onReasonChange, onSubmit }: any) => (
      <div data-testid="reason-for-change">
        <input
          aria-label="Reason for change"
          data-testid="reason-input"
          value={reasonForChange}
          onChange={(e) => onReasonChange(e.target.value)}
        />
        <button data-testid="reason-submit" onClick={onSubmit}>
          Submit Reason
        </button>
      </div>
    ),
  }),
);

describe("ChangeReviewForm", () => {
  const defaultProps = {
    versionId: 123,
    initialFormData: {
      test: "initial",
      reason_for_change: "Initial reason for change",
    },
    navigationInformation: {
      headerStepIndex: 1,
      headerSteps: [
        HeaderStep.OperationInformation,
        HeaderStep.ReportInformation,
        HeaderStep.EmissionsData,
        HeaderStep.AdditionalInformation,
        HeaderStep.ComplianceSummary,
        HeaderStep.SignOffSubmit,
      ],
      taskList: [
        {
          type: "Section" as const,
          title: "Operation Information",
          isChecked: true,
          isExpanded: false,
          isActive: false,
        },
        {
          type: "Section" as const,
          title: "Report Information",
          isChecked: true,
          isExpanded: false,
          isActive: false,
        },
      ],
      backUrl: "/back",
      continueUrl: "/continue",
    },
    registrationPurpose: "",
    changesData: Promise.resolve({
      changed: [],
      facility_changes_exceed_limit: false,
    }),
  };

  const nonFacilityChange: ChangeItem = {
    field: "root['operation_name']",
    oldValue: "Old name",
    newValue: "New name",
    change_type: "modified",
  };

  const facilityChange: ChangeItem = {
    field: "root['facility_reports']['Facility A']['facility_name']",
    oldValue: "Old facility",
    newValue: "Facility A",
    change_type: "modified",
  };

  const exceededLimitBanner =
    /The number of facility reports changed exceeds the maximum amount that can be displayed/;

  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("displays the changes when under the facility limit", async () => {
    await act(async () => {
      render(
        <ChangeReviewForm
          {...defaultProps}
          changesData={Promise.resolve({
            changed: [nonFacilityChange, facilityChange],
            facility_changes_exceed_limit: false,
          })}
        />,
      );
    });

    expect(await screen.findByText("Mocked ReviewChanges")).toBeVisible();
    expect(vi.mocked(ReviewChanges).mock.lastCall?.[0]).toEqual(
      expect.objectContaining({
        changes: [nonFacilityChange, facilityChange],
      }),
    );
    expect(screen.queryByText(exceededLimitBanner)).not.toBeInTheDocument();
  });

  it("shows the banner and the non-facility changes when the facility limit is exceeded", async () => {
    await act(async () => {
      render(
        <ChangeReviewForm
          {...defaultProps}
          changesData={Promise.resolve({
            changed: [nonFacilityChange],
            facility_changes_exceed_limit: true,
          })}
        />,
      );
    });

    expect(await screen.findByText(exceededLimitBanner)).toBeVisible();
    expect(screen.getByText("Mocked ReviewChanges")).toBeVisible();
    expect(vi.mocked(ReviewChanges).mock.lastCall?.[0]).toEqual(
      expect.objectContaining({ changes: [nonFacilityChange] }),
    );
  });

  it("shows only the banner when the limit is exceeded and nothing else changed", async () => {
    await act(async () => {
      render(
        <ChangeReviewForm
          {...defaultProps}
          changesData={Promise.resolve({
            changed: [],
            facility_changes_exceed_limit: true,
          })}
        />,
      );
    });

    expect(await screen.findByText(exceededLimitBanner)).toBeVisible();
    expect(screen.queryByText("Mocked ReviewChanges")).not.toBeInTheDocument();
  });

  it("renders the reason for change form while the changes are still loading", () => {
    render(
      <ChangeReviewForm
        {...defaultProps}
        changesData={new Promise(() => {})}
      />,
    );

    expect(screen.getByTestId("reason-input")).toBeVisible();
    expect(screen.queryByText("Mocked ReviewChanges")).not.toBeInTheDocument();
  });

  it("updates reason for change when input changes", () => {
    render(<ChangeReviewForm {...defaultProps} />);
    const reasonInput = screen.getByTestId("reason-input");
    fireEvent.change(reasonInput, { target: { value: "Updated reason" } });
    expect(reasonInput).toHaveValue("Updated reason");
  });

  it("handles successful submission", async () => {
    actionHandler.mockResolvedValue({
      success: true,
    });
    render(<ChangeReviewForm {...defaultProps} />);
    fireEvent.click(screen.getByTestId("submit-button"));
    await waitFor(() => {
      expect(actionHandler).toHaveBeenCalledWith(
        "reporting/report-version/123",
        "POST",
        "reporting/reports/123/review-changes",
        expect.any(Object),
      );
    });
    expect(mockRouterPush).toHaveBeenCalledWith("/continue");
  });

  it("displays an error message when the request fails", async () => {
    const errorMessage = "Unable to complete the request.";
    actionHandler.mockResolvedValueOnce({
      error: errorMessage,
    });
    render(<ChangeReviewForm {...defaultProps} />);
    fireEvent.click(screen.getByTestId("submit-button"));
    expect(await screen.findByText(errorMessage)).toBeVisible();
    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      "reporting/report-version/123",
      "POST",
      "reporting/reports/123/review-changes",
      expect.anything(),
    );
    expect(mockRouterPush).not.toHaveBeenCalled();
  });
});
