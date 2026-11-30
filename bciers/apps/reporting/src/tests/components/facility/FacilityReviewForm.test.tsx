import {
  render,
  act,
  waitFor,
  screen,
  fireEvent,
} from "@testing-library/react";
import { actionHandler } from "@bciers/actions";
import MultiStepFormWithTaskList from "@bciers/components/form/MultiStepFormWithTaskList";
import {
  FacilityReview,
  FacilityReviewFormData,
} from "@reporting/src/app/components/facility/FacilityReviewForm";
import { dummyNavigationInformation } from "@reporting/src/tests/components/taskList/utils";
import { buildFacilitySchema } from "@reporting/src/data/jsonSchema/facilities";

// Mocks for external dependencies
vi.mock("@bciers/actions", () => ({
  actionHandler: vi.fn(),
}));
vi.mock("@bciers/utils/src/serializeSearchParams", () => ({
  default: vi.fn(),
}));
// Mocking MultiStepFormWithTaskList
vi.mock("@bciers/components/form/MultiStepFormWithTaskList", () => {
  return {
    default: vi.fn(({ errors }: { errors: any[] }) => (
      <div>
        {errors && errors.length > 0 && (
          <ul>
            {errors.map((error, index) => (
              <li key={index}>{error}</li>
            ))}
          </ul>
        )}
      </div>
    )),
  };
});

const mockActionHandler = actionHandler as ReturnType<typeof vi.fn>;
const mockMultiStepFormWithTaskList = MultiStepFormWithTaskList as ReturnType<
  typeof vi.fn
>;

const mockActivitiesData: {
  name: string;
  id: number;
  applicable_to: string;
}[] = [{ name: "Activity 1", id: 1, applicable_to: "abc" }];

const mockOtherActivities: {
  name: string;
  id: number;
  applicable_to: string;
}[] = [{ name: "Activity 2", id: 2, applicable_to: "abc" }];

const mockSchema = { testSchema: true };

const mockFormData: FacilityReviewFormData = {
  operation_id: "1234",
  facility_name: "Test Facility",
  facility_type: "Test Type",
  facility_bcghgid: null,
  facility_activities: ["Activity 1"],
  other_activities: [],
  facility: "abcd",
};

const renderFacilityReview = (
  formData: FacilityReviewFormData = mockFormData,
) => (
  <FacilityReview
    version_id={1000}
    facility_id="abcd"
    facilityActivities={mockActivitiesData}
    otherActivities={mockOtherActivities}
    navigationInformation={dummyNavigationInformation}
    formsData={formData}
    schema={mockSchema}
    operationId="1234"
  />
);

const mockFormDataWithoutActivities: FacilityReviewFormData = {
  operation_id: "1234",
  facility_name: "Test Facility",
  facility_type: "Test Type",
  facility_bcghgid: null,
  facility_activities: [],
  other_activities: [],
  facility: "abcd",
};

const renderFacilityReviewWithoutActivities = (
  formData: FacilityReviewFormData = mockFormDataWithoutActivities,
) => (
  <FacilityReview
    version_id={1000}
    facility_id="abcd"
    facilityActivities={mockActivitiesData}
    otherActivities={mockOtherActivities}
    navigationInformation={dummyNavigationInformation}
    formsData={formData}
    schema={mockSchema}
    operationId="1234"
  />
);

describe("The FacilityReview component", () => {
  beforeEach(() => {
    vi.resetAllMocks();
  });

  it("calls the actionHandler on form submission", async () => {
    mockActionHandler.mockResolvedValue({}); // Mocking successful response

    render(renderFacilityReview());

    const calledProps = mockMultiStepFormWithTaskList.mock.calls[0][0];

    await act(() => calledProps.onSubmit());

    expect(mockActionHandler).toHaveBeenCalledWith(
      "reporting/report-version/1000/facility-report/abcd",
      "POST",
      "reporting/reports/1000/facilities/abcd/review-facility-information",
      {
        body: '{"operation_id":"1234","facility_name":"Test Facility","facility_type":"Test Type","facility_bcghgid":null,"facility_activities":["Activity 1"],"other_activities":[],"facility":"abcd","activities":[1]}',
      },
    );
  });

  it("updates the form data when onChange is called", async () => {
    render(renderFacilityReview());

    const changeHandlerUnderTest =
      mockMultiStepFormWithTaskList.mock.calls[0][0].onChange;

    await act(() =>
      changeHandlerUnderTest({
        formData: {
          operation_id: "1234",
          facility_name: "Test Facility",
          facility_type: "Test Type",
          facility_bcghgid: null,
          facility_activities: ["Activity 1"],
          other_activities: ["Activity 2"],
          facility: "abcd",
        },
      }),
    );

    expect(mockMultiStepFormWithTaskList).toHaveBeenCalledTimes(2);
    expect(
      mockMultiStepFormWithTaskList.mock.calls[1][0].formData,
    ).toStrictEqual({
      operation_id: "1234",
      facility_name: "Test Facility",
      facility_type: "Test Type",
      facility_bcghgid: null,
      facility_activities: ["Activity 1"],
      other_activities: ["Activity 2"],
      facility: "abcd",
    });
  });

  it("displays an error message when the request fails", async () => {
    const errorMessage = "Unable to complete the request.";

    mockActionHandler.mockResolvedValueOnce({
      error: errorMessage,
    });

    render(renderFacilityReview());

    const calledProps = mockMultiStepFormWithTaskList.mock.calls[0][0];

    await act(async () => {
      await calledProps.onSubmit();
    });

    expect(await screen.findByText(errorMessage)).toBeVisible();

    expect(mockActionHandler).toHaveBeenCalledTimes(1);
    expect(mockActionHandler).toHaveBeenCalledWith(
      "reporting/report-version/1000/facility-report/abcd",
      "POST",
      "reporting/reports/1000/facilities/abcd/review-facility-information",
      expect.anything(),
    );
  });

  it("shows error on submit when there are no activities", async () => {
    const { getByText } = render(renderFacilityReviewWithoutActivities());

    const calledProps = mockMultiStepFormWithTaskList.mock.calls[0][0];

    await act(() => calledProps.onSubmit());

    await waitFor(() => {
      expect(getByText("You must select at least one activity.")).toBeVisible();
    });

    expect(mockActionHandler).not.toHaveBeenCalled();
  });

  it("includes sync button in uiSchema when isSyncAllowed is true", async () => {
    render(
      <FacilityReview
        version_id={1000}
        facility_id="abcd"
        facilityActivities={mockActivitiesData}
        otherActivities={mockOtherActivities}
        navigationInformation={dummyNavigationInformation}
        formsData={mockFormData}
        schema={mockSchema}
        operationId="1234"
        isSyncAllowed={true}
      />,
    );

    const calledProps = mockMultiStepFormWithTaskList.mock.calls[0][0];

    // Verify that sync_button has the onSync function in uiSchema
    expect(calledProps.uiSchema.sync_button).toBeDefined();
    expect(calledProps.uiSchema.sync_button["ui:options"]).toBeDefined();
    expect(
      calledProps.uiSchema.sync_button["ui:options"].onSync,
    ).toBeInstanceOf(Function);
  });

  it("does not include sync button in uiSchema when isSyncAllowed is false", async () => {
    render(
      <FacilityReview
        version_id={1000}
        facility_id="abcd"
        facilityActivities={mockActivitiesData}
        otherActivities={mockOtherActivities}
        navigationInformation={dummyNavigationInformation}
        formsData={mockFormData}
        schema={mockSchema}
        operationId="1234"
        isSyncAllowed={false}
      />,
    );

    const calledProps = mockMultiStepFormWithTaskList.mock.calls[0][0];

    // Verify that sync_button does not have the onSync function in uiSchema when isSyncAllowed is false
    expect(
      calledProps.uiSchema.sync_button["ui:options"]?.onSync,
    ).toBeUndefined();
  });

  describe("when removing an activity with reported data", () => {
    const formDataWithBothActivityLists: FacilityReviewFormData = {
      ...mockFormData,
      facility_activities: ["Activity 1"],
      other_activities: ["Activity 2"],
    };
    const activityRemovalText =
      "Are you sure you want to remove this activity? If you proceed, any data entered for this activity will be removed from this report.";

    const renderWithReportedActivities = (reportedActivityIds: number[]) =>
      render(
        <FacilityReview
          version_id={1000}
          facility_id="abcd"
          facilityActivities={mockActivitiesData}
          otherActivities={mockOtherActivities}
          navigationInformation={dummyNavigationInformation}
          formsData={formDataWithBothActivityLists}
          schema={mockSchema}
          operationId="1234"
          reportedActivityIds={reportedActivityIds}
        />,
      );

    const latestFormProps = () =>
      mockMultiStepFormWithTaskList.mock.lastCall?.[0];

    const changeActivities = (
      facilityActivities: string[],
      otherActivities: string[],
    ) =>
      act(() =>
        latestFormProps().onChange({
          formData: {
            ...formDataWithBothActivityLists,
            facility_activities: facilityActivities,
            other_activities: otherActivities,
          },
        }),
      );

    it.each([
      ["facility_activities", 1, [[], ["Activity 2"]]],
      ["other_activities", 2, [["Activity 1"], []]],
    ] as const)(
      "shows the modal when removing a reported activity from %s",
      async (_field, reportedActivityId, [facilityActivities, others]) => {
        renderWithReportedActivities([reportedActivityId]);

        await changeActivities([...facilityActivities], [...others]);

        expect(await screen.findByRole("dialog")).toHaveTextContent(
          activityRemovalText,
        );
      },
    );

    it("does not show the modal when the removed activity has no reported data", async () => {
      renderWithReportedActivities([2]);

      await changeActivities([], ["Activity 2"]);

      expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
      expect(latestFormProps().formData.facility_activities).toEqual([]);
    });

    it("restores the activity when removal is cancelled", async () => {
      renderWithReportedActivities([1]);

      await changeActivities([], ["Activity 2"]);
      fireEvent.click(await screen.findByRole("button", { name: "Cancel" }));

      await waitFor(() => {
        expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
      });
      expect(latestFormProps().formData).toStrictEqual(
        formDataWithBothActivityLists,
      );
    });

    it("removes the activity and saves the new list when removal is confirmed", async () => {
      mockActionHandler.mockResolvedValue({});
      renderWithReportedActivities([1]);

      await changeActivities([], ["Activity 2"]);
      fireEvent.click(
        await screen.findByRole("button", { name: "Remove activity" }),
      );

      await waitFor(() => {
        expect(screen.queryByRole("dialog")).not.toBeInTheDocument();
      });
      await act(() => latestFormProps().onSubmit());

      const body = JSON.parse(mockActionHandler.mock.calls[0][3].body);
      expect(body.activities).toEqual([2]);
    });
  });

  it("schema includes info_note and sync_button when isSyncAllowed is true", () => {
    const schemaWithSync = buildFacilitySchema(
      mockActivitiesData,
      mockOtherActivities,
      true,
    );

    // Verify info_note and sync_button are in the schema properties
    expect(schemaWithSync.properties?.info_note).toBeDefined();
    expect(schemaWithSync.properties?.sync_button).toBeDefined();
  });

  it("schema excludes info_note and sync_button when isSyncAllowed is false", () => {
    const schemaWithoutSync = buildFacilitySchema(
      mockActivitiesData,
      mockOtherActivities,
      false,
    );

    // Verify info_note and sync_button are NOT in the schema properties
    expect(schemaWithoutSync.properties?.info_note).toBeUndefined();
    expect(schemaWithoutSync.properties?.sync_button).toBeUndefined();
  });
});
