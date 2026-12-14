import { render, screen } from "@testing-library/react";
import { renderDiffTree } from "@reporting/src/app/components/changeReview/utils/activityViewHelpers";

describe("renderDiffTree", () => {
  it("renders the old and new object for a modified object change", () => {
    render(
      <div>
        {renderDiffTree([
          {
            segs: ["fuels", "0"],
            change: {
              field: "['fuels'][0]",
              change_type: "modified",
              oldValue: { fuelType: { fuelName: "Acetylene" } },
              newValue: { fuelType: { fuelName: "E-waste" } },
            },
          },
        ])}
      </div>,
    );

    expect(screen.getByText("Acetylene")).toHaveStyle(
      "text-decoration: line-through",
    );
    expect(screen.getByText("E-waste")).not.toHaveStyle(
      "text-decoration: line-through",
    );
  });
});
