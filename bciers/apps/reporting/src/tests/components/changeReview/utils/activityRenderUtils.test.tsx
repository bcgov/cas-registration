import { render, screen } from "@testing-library/react";
import { renderObject } from "@reporting/src/app/components/changeReview/utils/activityRenderUtils";

const fuel = {
  fuelType: {
    fuelName: "Diesel",
    fuelClassification: "Non-biomass",
    fuelUnit: "kilolitres",
  },
  fuelDescription: "Diesel fuel",
  annualFuelAmount: 12000,
};

describe("renderObject fuel units", () => {
  it("renders the fuel unit beside the annual fuel amount", () => {
    render(<div>{renderObject([fuel], "fuels")}</div>);

    const input = screen.getByRole("textbox", { name: "Annual Fuel Amount" });
    expect(input).toHaveValue("12,000");
    expect(input.closest("span")).toHaveTextContent("kilolitres");
  });

  it("does not render fuel unit as a separate row", () => {
    render(<div>{renderObject([fuel], "fuels")}</div>);

    expect(screen.queryByText(/Fuel Unit:/)).not.toBeInTheDocument();
    expect(screen.getAllByText("kilolitres")).toHaveLength(1);
  });

  it("renders no unit when the fuel type has no unit", () => {
    const { fuelUnit: _unit, ...fuelTypeWithoutUnit } = fuel.fuelType;
    render(
      <div>
        {renderObject([{ ...fuel, fuelType: fuelTypeWithoutUnit }], "fuels")}
      </div>,
    );

    expect(screen.queryByText("kilolitres")).not.toBeInTheDocument();
    expect(
      screen.getByRole("textbox", { name: "Annual Fuel Amount" }),
    ).toBeInTheDocument();
  });

  it("does not add the unit to non-fuel-amount numbers", () => {
    render(
      <div>
        {renderObject(
          [{ ...fuel, emissions: [{ gasType: "CO2", emission: 11000 }] }],
          "fuels",
        )}
      </div>,
    );

    expect(screen.getAllByText("kilolitres")).toHaveLength(1);
  });
});
