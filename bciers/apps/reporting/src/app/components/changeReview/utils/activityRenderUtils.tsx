import React from "react";
import { NumberField } from "@base-ui/react/number-field";
import transformToNumberOrUndefined from "@bciers/utils/src/transformToNumberOrUndefined";
import { numberStyles } from "@reporting/src/app/components/finalReview/formCustomization/FinalReviewStringField";
import {
  formatKey,
  singularizeLabel,
  sortMethodologyEntries,
} from "@reporting/src/app/components/shared/activityRenderUtils";
import {
  dataCardClasses,
  verticalBorderClasses,
} from "@reporting/src/app/components/changeReview/constants/styles";

type FieldDisplayTitles = Record<string, string>;

const FIELD_DISPLAY_TITLES_KEY = "_field_display_titles";

const getFieldLabel = (key: string, fieldDisplayTitles: FieldDisplayTitles) =>
  fieldDisplayTitles[key] ?? formatKey(key);

const getFieldDisplayTitles = (
  obj: unknown,
  inheritedFieldDisplayTitles: FieldDisplayTitles,
): FieldDisplayTitles => {
  if (!obj || typeof obj !== "object" || Array.isArray(obj)) {
    return inheritedFieldDisplayTitles;
  }

  const localTitles = (obj as Record<string, unknown>)[
    FIELD_DISPLAY_TITLES_KEY
  ];

  if (
    !localTitles ||
    typeof localTitles !== "object" ||
    Array.isArray(localTitles)
  ) {
    return inheritedFieldDisplayTitles;
  }

  return {
    ...inheritedFieldDisplayTitles,
    ...(localTitles as FieldDisplayTitles),
  };
};

export const getDeletedStyles = (isDeleted: boolean): React.CSSProperties =>
  isDeleted ? { textDecoration: "line-through", color: "#666" } : {};

const NUMBER_FORMAT: Intl.NumberFormatOptions = { maximumFractionDigits: 4 };
const numberFormatter = new Intl.NumberFormat(undefined, NUMBER_FORMAT);

export const renderNumberField = (
  key: string,
  deletedStyles: React.CSSProperties,
  value: number,
  label: string = key,
  inputStyles: React.CSSProperties = {},
): React.ReactNode => (
  <NumberField.Root
    name={key}
    disabled
    value={transformToNumberOrUndefined(value)}
    format={NUMBER_FORMAT}
  >
    <NumberField.Group>
      <NumberField.Input
        style={{ ...numberStyles, ...inputStyles, ...deletedStyles }}
        name={key}
        aria-label={label}
      />
    </NumberField.Group>
  </NumberField.Root>
);

/**
 * Renders a number field followed by its unit
 */
export const renderNumberWithUnit = (
  key: string,
  deletedStyles: React.CSSProperties,
  value: number,
  label: string,
  unit: string,
): React.ReactNode => {
  const numberValue = transformToNumberOrUndefined(value);
  const formattedLength =
    numberValue === undefined ? 1 : numberFormatter.format(numberValue).length;

  return (
    <span className="flex items-center gap-1">
      {renderNumberField(key, deletedStyles, value, label, {
        width: `${formattedLength + 1}ch`,
      })}
      <span className="whitespace-nowrap text-bc-bg-blue" style={deletedStyles}>
        {unit}
      </span>
    </span>
  );
};

const getFuelUnit = (obj: Record<string, unknown>): string | undefined => {
  const fuelType = obj.fuelType as Record<string, unknown> | undefined;
  return typeof fuelType?.fuelUnit === "string" && fuelType.fuelUnit
    ? fuelType.fuelUnit
    : undefined;
};

/**
 * Renders a number, with the fuel unit beside it when one is provided.
 * Assumes every numeric field alongside a fuelType (e.g. annualFuelAmount,
 * q1FuelAmount) is measured in that fuel's unit.
 */
const renderNumberValue = (
  key: string,
  deletedStyles: React.CSSProperties,
  value: number,
  label: string,
  fuelUnit?: string,
): React.ReactNode =>
  fuelUnit
    ? renderNumberWithUnit(key, deletedStyles, value, label, fuelUnit)
    : renderNumberField(key, deletedStyles, value, label);

/** Renders a single `label: value` row. Handles numbers with NumberField, others as text. */
export const renderField = (
  key: string,
  value: unknown,
  deletedStyles: React.CSSProperties,
  fieldDisplayTitles: FieldDisplayTitles = {},
): React.ReactNode => {
  const label = (
    <strong style={deletedStyles}>
      {getFieldLabel(key, fieldDisplayTitles)}:
    </strong>
  );

  const wrapper = (children: React.ReactNode) => (
    <div className="mb-1 flex items-center gap-1">
      {label}
      {children}
    </div>
  );

  if (typeof value === "number") {
    return wrapper(
      renderNumberField(
        key,
        deletedStyles,
        value,
        getFieldLabel(key, fieldDisplayTitles),
      ),
    );
  }

  return wrapper(<span style={deletedStyles}>{String(value)}</span>);
};

/** Renders a blue "N+1" section heading. */
export const renderHeading = (title: string, isDeleted: boolean) => (
  <strong
    className={`${isDeleted ? "line-through text-[#666]" : "text-bc-bg-blue"} relative flex items-center`}
  >
    {title}
  </strong>
);

/** Recursively renders a value as React nodes. Arrays get "N+1" headings, objects render key-value pairs, primitives render as text. Special cases: carbonate emissions, ordered units, methodology periods, and flat fuelType. */
export const renderObject = (
  obj: unknown,
  labelPrefix = "",
  isDeleted = false,
  inheritedFieldDisplayTitles: FieldDisplayTitles = {},
): React.ReactNode => {
  const deletedStyles = getDeletedStyles(isDeleted);

  const fieldDisplayTitles = getFieldDisplayTitles(
    obj,
    inheritedFieldDisplayTitles,
  );

  // ---- Array branch -------------------------------------------------------
  if (Array.isArray(obj)) {
    return obj.map((item, index) => {
      const lower = labelPrefix.toLowerCase();
      const isObj = item && typeof item === "object" && !Array.isArray(item);

      // Special: sourceSubType units → reorder keys then delegate to renderObject
      if (lower === "units" && isObj && "sourceSubType" in item) {
        const unitObj = item as Record<string, unknown>;

        const orderedKeys = [
          "sourceSubType",
          ...Object.keys(unitObj).filter(
            (k) =>
              k !== "sourceSubType" &&
              k !== "type" &&
              !k.toLowerCase().includes("emissions"),
          ),
          ...Object.keys(unitObj).filter((k) =>
            k.toLowerCase().includes("emissions"),
          ),
        ];

        const orderedItem = Object.fromEntries(
          orderedKeys.map((k) => [k, unitObj[k]]),
        );

        return (
          <div key={`${labelPrefix}-${index}`} style={{ marginBottom: 12 }}>
            {renderHeading(`Source sub-type ${index + 1}:`, isDeleted)}
            <div className="ml-2.5">
              {renderObject(
                orderedItem,
                labelPrefix,
                isDeleted,
                fieldDisplayTitles,
              )}
            </div>
          </div>
        );
      }

      // Special: carbonate-use emissions → "Carbonate N:" instead of "Emission N:"
      const singularLabel =
        lower === "emissions" && isObj && "carbonateType" in item
          ? "Carbonate"
          : labelPrefix
            ? singularizeLabel(labelPrefix)
            : "";

      const title = singularLabel ? `${singularLabel} ${index + 1}:` : "";

      const containerClasses =
        lower === "emissions" ? `mb-2 ${verticalBorderClasses}` : "ml-5 mb-2";

      return (
        <div key={`${labelPrefix}-${index}`} className={containerClasses}>
          {title && renderHeading(title, isDeleted)}
          <div className="ml-2.5">
            {renderObject(item, labelPrefix, isDeleted, fieldDisplayTitles)}
          </div>
        </div>
      );
    });
  }

  // ---- Object branch ------------------------------------------------------
  if (obj && typeof obj === "object") {
    const fuelUnit = getFuelUnit(obj as Record<string, unknown>);

    return Object.entries(obj).map(([key, value], idx) => {
      if (key === FIELD_DISPLAY_TITLES_KEY) return null;

      const isObjOrArr = typeof value === "object" && value !== null;

      // Special: methodology object
      if (key === "methodology" && isObjOrArr && !Array.isArray(value)) {
        const methodologyFieldDisplayTitles = getFieldDisplayTitles(
          value,
          fieldDisplayTitles,
        );

        const mObj = value as Record<string, unknown>;

        const methodName =
          typeof mObj.methodology === "string" ? mObj.methodology : undefined;

        const rest = sortMethodologyEntries(
          Object.entries(mObj).filter(
            ([k]) => k !== "methodology" && k !== FIELD_DISPLAY_TITLES_KEY,
          ),
        );

        return (
          <div key={`${key}-${idx}`} className="mb-1">
            <div className="flex items-center gap-1">
              <strong style={deletedStyles}>Methodology:</strong>

              {methodName && <span style={deletedStyles}>{methodName}</span>}
            </div>

            {rest.map(([pKey, pVal], pIdx) => {
              // Any object-valued key (months, quarters, or any future period type)
              // is rendered as a blue sub-header with its fields indented beneath it.
              if (typeof pVal === "object" && pVal !== null) {
                return (
                  <div key={`${pKey}-${pIdx}`} className="ml-5 mb-2">
                    {renderHeading(
                      `${getFieldLabel(pKey, methodologyFieldDisplayTitles)}:`,
                      isDeleted,
                    )}

                    <div className="ml-4">
                      {renderObject(
                        pVal,
                        pKey,
                        isDeleted,
                        methodologyFieldDisplayTitles,
                      )}
                    </div>
                  </div>
                );
              }

              return (
                <div
                  key={`${pKey}-${pIdx}`}
                  className="mb-1 ml-5 flex items-center gap-1"
                >
                  <strong style={deletedStyles}>
                    {getFieldLabel(pKey, methodologyFieldDisplayTitles)}:
                  </strong>

                  <span style={deletedStyles}>{String(pVal)}</span>
                </div>
              );
            })}
          </div>
        );
      }

      // Special: fuelType — flatten children, no label. fuelUnit is shown beside
      if (key === "fuelType" && isObjOrArr && !Array.isArray(value)) {
        const { fuelUnit: _fuelUnit, ...fuelTypeFields } = value as Record<
          string,
          unknown
        >;
        return (
          <React.Fragment key={`${key}-${idx}`}>
            {renderObject(fuelTypeFields, "", isDeleted, fieldDisplayTitles)}
          </React.Fragment>
        );
      }

      // Default: suppress label for array-container keys (their contents already
      // get "N+1" headings) and for fuelType (rendered flat with no wrapper).
      const suppressLabel = Array.isArray(value) || key === "fuelType";

      return (
        <div
          key={`${key}-${idx}`}
          className={`mb-1 ${isObjOrArr ? "" : "flex items-center gap-1"}`}
        >
          {!suppressLabel && (
            <strong style={deletedStyles}>
              {getFieldLabel(key, fieldDisplayTitles)}:
            </strong>
          )}

          {isObjOrArr ? (
            <span style={deletedStyles}>
              {renderObject(value, key, isDeleted, fieldDisplayTitles)}
            </span>
          ) : typeof value === "number" ? (
            renderNumberValue(
              key,
              deletedStyles,
              value,
              getFieldLabel(key, fieldDisplayTitles),
              fuelUnit,
            )
          ) : (
            <span style={deletedStyles}>{String(value)}</span>
          )}
        </div>
      );
    });
  }

  return <span style={getDeletedStyles(isDeleted)}>{String(obj)}</span>;
};

// ---------------------------------------------------------------------------
// Fuel-specific renderers
// ---------------------------------------------------------------------------

/** Renders a fuel source-type row (shows only "fuel name" and "fuel unit"). */
export const renderFuels = (
  sourceTypeValue: Record<string, any>,
  deletedStyles: React.CSSProperties,
) => {
  const fieldDisplayTitles = getFieldDisplayTitles(sourceTypeValue, {});

  return (
    <div className={dataCardClasses}>
      {Object.entries(sourceTypeValue)
        .filter(([key]) =>
          ["fuel name", "fuel unit"].includes(key.toLowerCase()),
        )
        .map(([key, value]) =>
          renderField(key, value, deletedStyles, fieldDisplayTitles),
        )}
    </div>
  );
};
