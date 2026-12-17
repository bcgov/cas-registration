"use client";

import { useState, useEffect, useMemo, type ReactNode } from "react";
import { WidgetProps } from "@rjsf/utils";
import DataGrid from "@bciers/components/datagrid/DataGrid";
import applyComplianceUnitsColumns from "@/compliance/src/app/components/datagrid/models/apply-compliance-units/applyComplianceUnitsColumns";
import { BccrUnit } from "@/compliance/src/app/types";
import AlertNote from "@bciers/components/form/components/AlertNote";
import { ComplianceLimitStatus } from "@/compliance/src/app/components/compliance-summary/manage-obligation/apply-compliance-units/ApplyComplianceUnitsComponent";

const getComplianceLimitMessages = (
  limitPercent: number,
): Record<ComplianceLimitStatus, ReactNode | null> => ({
  EXCEEDS: (
    <AlertNote>
      The units selected exceed the remaining compliance-unit limit for this
      reporting year. Reduce the quantity to proceed.
    </AlertNote>
  ),
  EQUALS: (
    <AlertNote>
      You have reached the maximum compliance units that can be applied to this
      obligation (up to {limitPercent}% of the total obligation for this
      reporting year). Any remaining balance must be met with monetary
      payment(s).
    </AlertNote>
  ),
  BELOW: null,
});

const ApplyComplianceUnitsWidget = ({
  value,
  onChange,
  registry,
  readonly,
}: WidgetProps) => {
  const {
    chargeRate,
    complianceLimitStatus,
    isApplied,
    maxCreditUsagePercentage,
  } = registry.formContext;
  const limitPercent = Math.round(maxCreditUsagePercentage * 100);
  const [localUnits, setLocalUnits] = useState<BccrUnit[]>(value || []);

  // Update localUnits when value prop changes from the parent
  useEffect(() => {
    if (value && Array.isArray(value)) {
      // eslint-disable-next-line react-hooks/set-state-in-effect
      setLocalUnits(value);
    }
  }, [value]);

  const handleUnitUpdate = (updatedUnit: BccrUnit) => {
    const updatedUnits = localUnits.map((unit: BccrUnit) =>
      unit.id === updatedUnit.id ? updatedUnit : unit,
    );
    setLocalUnits(updatedUnits);
    onChange?.(updatedUnits);
  };

  const columns = applyComplianceUnitsColumns(
    chargeRate,
    readonly,
    handleUnitUpdate,
  );

  // Create a key that changes when localUnits changes to force DataGrid re-render
  const gridKey = useMemo(
    () =>
      localUnits.length.toString() +
      JSON.stringify(localUnits.map((u) => u.id)),
    [localUnits],
  );

  return (
    <div className="w-full">
      <p className="text-bc-text">
        Compliance units may cover up to {limitPercent}% of the total obligation
        for this reporting year, subject to each obligation&apos;s outstanding
        balance.
      </p>
      {!isApplied &&
        getComplianceLimitMessages(limitPercent)[
          complianceLimitStatus as ComplianceLimitStatus
        ]}
      <DataGrid
        key={gridKey}
        columns={columns}
        initialData={{ rows: localUnits, row_count: localUnits.length }}
        syncWithUrl={false}
        // Adjust the height of the grid and the overlay wrapper to fit the content
        sx={{
          "& .MuiDataGrid-virtualScroller": {
            height: "fit-content",
            minHeight: "10vh",
          },
          "& .MuiDataGrid-overlayWrapper": {
            width: "100%",
          },
          "& .MuiDataGrid-overlayWrapperInner": {
            width: "100% !important",
            // Same height MUI gives the empty grid (two rows), set in CSS rather than measured
            height:
              "var(--DataGrid-overlayHeight, calc(var(--height) * 2)) !important",
          },
        }}
      />
    </div>
  );
};

export default ApplyComplianceUnitsWidget;
