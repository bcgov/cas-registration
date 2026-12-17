import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { describe, expect, vi } from "vitest";
import { actionHandler, useRouter } from "@bciers/testConfig/mocks";
import userEvent from "@testing-library/user-event";
import SelectOperatorForm from "apps/administration/app/components/userOperators/SelectOperatorForm";
import { expectLink } from "@bciers/testConfig/helpers/expectLink";
import { id, operatorLegalName } from "./constants";

const operatorCRA = "123456789";
const radioLegalName = "Search by Business Legal Name";
const radioCRANumber = "Search by Canada Revenue Agency (CRA) Business Number";
const placeHolderLegalName = "Enter Business Legal Name";
const buttonLegalName = "Select Operator";
const craNumberDefaultText = "Enter CRA Business Number";
const buttonCRANumber = "Search Operator";
const requiredLegalName = "Business Legal Name is required";
const requiredCRANumber = "CRA Business Number should be 9 digits";
const responseLegalName = {
  id: id,
  legal_name: operatorLegalName,
  error: null,
};

const urlPush = `/select-operator/confirm/${id}?title=${operatorLegalName}`;

const mockPush = vi.fn(); // Create a mock function for router.push method
useRouter.mockReturnValue({
  push: mockPush,
});
// ⛏️ Helper function to click the submit button
async function clickSubmitButton(text: string) {
  const submitButton = screen.getByRole("button", { name: text });
  expect(submitButton).toHaveAttribute("type", "submit");
  expect(submitButton).toBeEnabled();
  await userEvent.click(submitButton);
}
// ⛏️ Helper function to click radio button search by...
async function selectSearchByCRANumber() {
  // Select Operator by CRA number...
  const radioOperatorCRANumber = screen.getByLabelText(radioCRANumber);
  fireEvent.click(radioOperatorCRANumber);
}
// ⛏️ Helper function to verify required field not found
async function verifyNoRequiredField() {
  // Initially, the form should render without any error messages
  const requiredCRAError = screen.queryByText(requiredCRANumber);
  expect(requiredCRAError).not.toBeInTheDocument();
  const requiredLegalNameError = screen.queryByText(requiredLegalName);
  expect(requiredLegalNameError).not.toBeInTheDocument();
}
// ⛏️ Helper function to verify operator is required
async function verifyRequiredOperator(requiredField: string) {
  // Verify the "Required field" error message to appear
  const errorMessages = await screen.findAllByText(requiredField);
  expect(errorMessages[0]).toBeVisible();
  // Ensure that the mockPush function has not been called, indicating no navigation
  expect(mockPush).not.toHaveBeenCalled();
}

describe("Select Operator Form", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    render(<SelectOperatorForm />);
  });
  it("renders the form correctly", async () => {
    // Verify the radio buttons radio buttons for searching by "Business Legal Name" and "CRA Business Number"
    const radioOperatorLegalName = screen.getByLabelText(radioLegalName);
    const radioOperatorCRANumber = screen.getByLabelText(radioCRANumber);
    expect(radioOperatorLegalName).toBeInTheDocument();
    expect(radioOperatorCRANumber).toBeInTheDocument();

    // Verify the searching default values - legal name
    expect(radioOperatorLegalName).toBeChecked();
    expect(radioOperatorCRANumber).not.toBeChecked();
    expect(
      screen.getByPlaceholderText(placeHolderLegalName),
    ).toBeInTheDocument();
    expect(screen.getByText(buttonLegalName)).toBeInTheDocument();

    // Verify the search_type radio button action changes - cra number
    fireEvent.click(radioOperatorCRANumber);
    expect(screen.getByLabelText(radioCRANumber)).toBeInTheDocument();
    expect(screen.getByText(buttonCRANumber)).toBeInTheDocument();
    // Verify the add operator button is available
    expectLink("Add Operator", "/select-operator/add-operator");
  });
  it("selects operator by legal name, submits form, and navigates on success", async () => {
    // Get the search field for entering the operator's legal name
    const searchField = screen.getByPlaceholderText(placeHolderLegalName);
    // Mock the response of the action handler to return the search response array
    actionHandler.mockResolvedValue([responseLegalName]);
    // Enter text into the search by input field - legal_name
    await userEvent.type(searchField, operatorLegalName);
    // Wait for the operator's legal name to appear in the dropdown options
    const operator1 = await screen.findByText(operatorLegalName);
    expect(operator1).toBeVisible();
    // Select the operator from the dropdown
    await userEvent.click(operator1);
    // Verify that the search field contains the operator's legal name
    expect(searchField).toHaveValue(operatorLegalName);

    // Mock the actionHandler to return an operator on submit
    actionHandler.mockResolvedValueOnce(responseLegalName);
    // Submit the form
    await clickSubmitButton(buttonLegalName);

    // Verify navigation to confirm operator page
    await waitFor(() => {
      expect(mockPush).toHaveBeenCalledWith(urlPush);
    });
  });
  it("selects operator by cra number, submits form, and navigates on success", async () => {
    // Select Search Operator by CRA number...
    selectSearchByCRANumber();
    // Get the search field for entering the operator's cra number
    const searchField = screen.getByPlaceholderText(craNumberDefaultText);
    // Enter text into the search by input field - cra_business_number
    await userEvent.type(searchField, operatorCRA);
    // Verify that the search field contains the operator's cra number
    expect(searchField).toHaveValue(operatorCRA);
    // Mock the actionHandler to return an operator on submit
    actionHandler.mockResolvedValueOnce(responseLegalName);
    // Submit the form
    await clickSubmitButton(buttonCRANumber);
    // Verify the required field alert is not trigered
    const requiredFieldError = screen.queryByText(requiredCRANumber);
    expect(requiredFieldError).not.toBeInTheDocument();
    // Verify navigation to confirm operator page
    await waitFor(() => {
      expect(mockPush).toHaveBeenCalledWith(urlPush);
    });
  });
  it("keeps the entered legal name and shows the no results message when it does not exist", async () => {
    const noResultsMessage = "No results found. Retry or create an operator.";
    const searchField = screen.getByPlaceholderText(placeHolderLegalName);
    actionHandler.mockResolvedValue([]);
    await userEvent.type(searchField, "zzz");
    expect(await screen.findByText(noResultsMessage)).toBeVisible();

    await clickSubmitButton(buttonLegalName);

    expect(await screen.findByRole("alert")).toHaveTextContent(
      noResultsMessage,
    );
    expect(searchField).toHaveValue("zzz");
    expect(screen.queryByText(requiredLegalName)).not.toBeInTheDocument();
    expect(mockPush).not.toHaveBeenCalled();
  });
  it("only shows the required field error when a legal name with no results is cleared", async () => {
    const noResultsMessage = "No results found. Retry or create an operator.";
    const searchField = screen.getByPlaceholderText(placeHolderLegalName);
    actionHandler.mockResolvedValue([]);
    await userEvent.type(searchField, "zzz");
    await clickSubmitButton(buttonLegalName);
    expect(await screen.findByRole("alert")).toHaveTextContent(
      noResultsMessage,
    );

    await userEvent.click(screen.getByLabelText("Clear"));
    await clickSubmitButton(buttonLegalName);

    await verifyRequiredOperator(requiredLegalName);
    expect(screen.queryByText("Enter letters only")).not.toBeInTheDocument();
    expect(screen.queryByText(noResultsMessage)).not.toBeInTheDocument();

    // The form still accepts a new name after the errors
    await userEvent.type(searchField, "yyy");
    // Wait for the debounced search so it doesn't run during a later test
    await waitFor(() => {
      expect(actionHandler).toHaveBeenLastCalledWith(
        "registration/operators/search?legal_name=yyy",
        "GET",
      );
    });
    await clickSubmitButton(buttonLegalName);
    expect(await screen.findByRole("alert")).toHaveTextContent(
      noResultsMessage,
    );
    expect(searchField).toHaveValue("yyy");
  });
  it("shows required field error when legal_name is not provided", async () => {
    // Initially, the form should render without any error messages
    await verifyNoRequiredField();
    // Attempt to submit the form without entering a legal_name
    await clickSubmitButton(buttonLegalName);
    // Verify the "Required field" error message to appear and form is not submited
    await verifyRequiredOperator(requiredLegalName);
  });
  it("shows required field error when cra number is not provided", async () => {
    // Initially, the form should render without any error messages
    await verifyNoRequiredField();
    // Select Search Operator by CRA number...
    selectSearchByCRANumber();
    // Attempt to submit the form without entering a cra number
    await clickSubmitButton(buttonCRANumber);
    // Verify the "Required field" error message to appear and form is not submited
    await verifyRequiredOperator(requiredCRANumber);
  });

  it("displays an error message when the search response has an unexpected format", async () => {
    selectSearchByCRANumber();
    const searchField = screen.getByPlaceholderText(craNumberDefaultText);
    await userEvent.type(searchField, operatorCRA);
    actionHandler.mockResolvedValueOnce([]);
    await clickSubmitButton(buttonCRANumber);
    expect(
      await screen.findByText("Unexpected response format from server."),
    ).toBeVisible();
    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operators/search?cra_business_number=${operatorCRA}`,
      "GET",
      "/select-operator",
    );
    expect(mockPush).not.toHaveBeenCalled();
  });

  it("displays an error message when the search request fails", async () => {
    const errorMessage = "No operator found with this CRA Business Number.";
    selectSearchByCRANumber();
    const searchField = screen.getByPlaceholderText(craNumberDefaultText);
    await userEvent.type(searchField, operatorCRA);
    // actionHandler GET resolves normally
    actionHandler.mockResolvedValueOnce({
      error: errorMessage,
    });
    await clickSubmitButton(buttonCRANumber);
    expect(await screen.findByText(errorMessage)).toBeVisible();
    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operators/search?cra_business_number=${operatorCRA}`,
      "GET",
      "/select-operator",
    );
    expect(mockPush).not.toHaveBeenCalled();
  });

  it("displays an error message when the search request throws", async () => {
    const errorMessage = "Internal Server Error";
    selectSearchByCRANumber();
    const searchField = screen.getByPlaceholderText(craNumberDefaultText);
    await userEvent.type(searchField, operatorCRA);
    // actionHandler GET throws
    actionHandler.mockRejectedValueOnce(new Error(errorMessage));
    await clickSubmitButton(buttonCRANumber);
    expect(await screen.findByText(errorMessage)).toBeVisible();
    expect(actionHandler).toHaveBeenCalledTimes(1);
    expect(actionHandler).toHaveBeenCalledWith(
      `registration/operators/search?cra_business_number=${operatorCRA}`,
      "GET",
      "/select-operator",
    );
    expect(mockPush).not.toHaveBeenCalled();
  });
});
