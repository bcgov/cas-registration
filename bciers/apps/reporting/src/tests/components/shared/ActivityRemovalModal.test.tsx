import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import ActivityRemovalModal from "@reporting/src/app/components/shared/ActivityRemovalModal";

const mockOnCancel = vi.fn();
const mockOnConfirm = vi.fn();

const defaultProps = {
  open: true,
  activityName: "General stationary combustion",
  onCancel: mockOnCancel,
  onConfirm: mockOnConfirm,
};

describe("The ActivityRemovalModal component", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("renders the modal", () => {
    render(<ActivityRemovalModal {...defaultProps} />);
    expect(screen.getByText("Confirmation")).toBeVisible();
    expect(screen.getByRole("dialog")).toHaveTextContent(
      "Are you sure you want to remove General stationary combustion? If you proceed, any data entered for this activity will be removed from this report.",
    );
    expect(screen.getByText("General stationary combustion").tagName).toBe(
      "STRONG",
    );
    expect(
      screen.getByRole("button", { name: "Remove activity" }),
    ).toBeVisible();
  });

  it("renders facility-specific wording when scope is facility", () => {
    render(<ActivityRemovalModal {...defaultProps} scope="facility" />);
    expect(screen.getByRole("dialog")).toHaveTextContent(
      "Are you sure you want to remove General stationary combustion? If you proceed, any data entered for this activity will be removed from this facility's report.",
    );
  });

  it("does not render the modal if open is false", () => {
    render(<ActivityRemovalModal {...defaultProps} open={false} />);
    expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
  });

  it("calls onCancel", async () => {
    render(<ActivityRemovalModal {...defaultProps} />);
    await userEvent.click(screen.getByRole("button", { name: "Cancel" }));
    expect(mockOnCancel).toHaveBeenCalled();
    expect(mockOnConfirm).not.toHaveBeenCalled();
  });

  it("calls onConfirm", async () => {
    render(<ActivityRemovalModal {...defaultProps} />);
    await userEvent.click(
      screen.getByRole("button", { name: "Remove activity" }),
    );
    expect(mockOnConfirm).toHaveBeenCalled();
    expect(mockOnCancel).not.toHaveBeenCalled();
  });
});
