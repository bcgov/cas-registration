"use client";
import React, { useEffect } from "react";

import {
  FacilityReport,
  FacilityReportLFO,
  OperationEmissionSummary,
  ReportAdditionalData,
  ReportComplianceSummary,
  ReportData,
  ReportElectricityImportData,
  ReportNewEntrant,
  ReportOperation,
  ReportPersonResponsible,
} from "../reportTypes";
import {
  additionalDataFields,
  complianceSummaryFields,
  eioFields,
  operationEmissionSummaryFields,
  operationFields,
  personResponsibleFields,
  reportNewEntrantFields,
} from "@reporting/src/app/components/finalReview/finalReviewFields";
import { FacilityReportSection } from "@reporting/src/app/components/shared/FacilityReportSection";
import FinalReviewFacilityGrid from "@reporting/src/app/components/finalReview/FinalReviewFacilityGrid";
import { SectionReview } from "@reporting/src/app/components/finalReview/templates/SectionReview";
import {
  ReportingFlow,
  ReportingOrigin,
} from "@reporting/src/app/components/taskList/types";
import EmissionsAttributableForComplianceCalculationBreakdown from "@reporting/src/app/components/complianceSummary/EmissionsAttributableForComplianceCalculationBreakdown";
import {
  ComplianceSummaryFormProduct,
  EmissionsAttributableForComplianceTotals,
} from "@reporting/src/app/components/complianceSummary/types";
import { flowHelpers } from "@reporting/src/app/components/taskList/flowHelpers";

interface Props {
  data: ReportData | null;
  version_id: number;
  origin?: ReportingOrigin;
  flow: ReportingFlow;
}

interface ReportFieldConfig {
  label?: string;
  key?: string;
  heading?: string;
  unit?: string;
}

interface ReportSectionConfig {
  title: string;
  condition?: (reportData: ReportData) => boolean;
  getData?: (
    reportData: ReportData,
  ) =>
    | ReportData
    | ReportComplianceSummary
    | ReportElectricityImportData
    | ReportAdditionalData
    | ReportNewEntrant
    | OperationEmissionSummary
    | ReportPersonResponsible
    | ReportOperation;
  fields?: (reportData: ReportData) => ReportFieldConfig[];
  render?: () => React.JSX.Element | null;
  renderChildren?: (reportData: ReportData) => React.ReactNode;
  id?: string;
}

const stringifyNumbers = <T,>(value: unknown): T => {
  if (typeof value === "number") return String(value) as T;
  if (Array.isArray(value)) return value.map(stringifyNumbers) as T;
  if (value && typeof value === "object")
    return Object.fromEntries(
      Object.entries(value).map(([k, v]) => [k, stringifyNumbers(v)]),
    ) as T;
  return value as T;
};

const renderComplianceBreakdown = (
  summary: ReportComplianceSummary,
  reportingYear: number,
) => (
  <EmissionsAttributableForComplianceCalculationBreakdown
    emissionsAttributableForComplianceTotals={stringifyNumbers<EmissionsAttributableForComplianceTotals>(
      summary.emissions_attributable_for_compliance_totals,
    )}
    productionPeriod={summary.production_period}
    isNewEntrant={summary.is_new_entrant}
    products={stringifyNumbers<ComplianceSummaryFormProduct[]>(
      summary.products,
    )}
    emissionsAttributableForCompliance={String(
      summary.emissions_attributable_for_compliance,
    )}
    reportingYear={reportingYear}
    alwaysExpanded={true}
  />
);

export const FinalReviewReportSections: React.FC<Props> = ({
  version_id,
  data,
  origin,
  flow,
}) => {
  useEffect(() => {
    if (data) {
      const hash = window.location.hash;
      if (hash) {
        const el = document.querySelector(hash);
        if (el) {
          el.scrollIntoView({ behavior: "smooth" });
        }
      }
    }
  }, [data]);

  if (!data) return null;

  const { isEIO, isLFO, isReportingOnly, isNewEntrant } = flowHelpers(flow);

  const facilityReportsLFO: FacilityReportLFO[] = isLFO
    ? (data.facility_reports as FacilityReportLFO[])
    : [];

  const facilityReports: FacilityReport[] = !isLFO
    ? (data.facility_reports as FacilityReport[])
    : [];

  const renderFacilityReportInformation = () => {
    if (!data?.facility_reports) return null;
    if (isLFO) {
      // For LFO, render the grid
      return (
        <div id="facility-grid" className="print:hidden">
          <FinalReviewFacilityGrid
            data={facilityReportsLFO.map(
              (facilityReport: FacilityReportLFO) => ({
                facility: facilityReport.facility,
                facility_name: facilityReport.facility_name,
              }),
            )}
            version_id={version_id}
            origin={origin}
          />
        </div>
      );
    }

    // For other flows, render individual FacilityReportSection
    return (
      <>
        {facilityReports &&
          Object.entries(facilityReports).map(
            ([facilityKey, facilityReport]: [string, FacilityReport]) => (
              <FacilityReportSection
                key={facilityKey}
                facilityName={facilityReport.facility_name}
                facilityData={facilityReport}
                showProductionData={!isReportingOnly}
              />
            ),
          )}
      </>
    );
  };

  const sectionConfigs: ReportSectionConfig[] = [
    {
      title: "Reason for Change",
      condition: (reportData: ReportData) => reportData.is_supplementary_report,
      getData: (reportData: ReportData) => reportData,
      fields: () => [
        {
          label: "Reason for submitting supplementary report",
          key: "reason_for_change",
        },
      ],
    },
    {
      title: "Review Operation Information",
      getData: (reportData: ReportData) => reportData.report_operation,
      fields: () => operationFields(isEIO, isReportingOnly),
    },
    {
      title: "Person Responsible for Submitting Report",
      getData: (reportData: ReportData) => reportData.report_person_responsible,
      fields: () => personResponsibleFields,
    },
    {
      title: "Electricity Import Data",
      condition: (reportData: ReportData) =>
        isEIO && !!reportData.report_electricity_import_data,
      getData: (reportData: ReportData) =>
        reportData.report_electricity_import_data[0],
      fields: () => eioFields,
    },
    {
      title: "Facility Reports",
      condition: (reportData: ReportData) =>
        !isEIO && !!reportData.facility_reports,
      render: renderFacilityReportInformation,
      id: "facility-reports",
    },
    {
      title: "Additional Reporting Data",
      condition: (reportData: ReportData) =>
        !isEIO && !!reportData.report_additional_data,
      getData: (reportData: ReportData) => reportData.report_additional_data,
      fields: (reportData: ReportData) =>
        additionalDataFields(reportData.report_additional_data),
    },
    {
      title: "Report New Entrant Information",
      condition: (reportData: ReportData) =>
        isNewEntrant && reportData.report_new_entrant.length > 0,
      getData: (reportData: ReportData) => {
        const newEntrant = reportData.report_new_entrant[0];
        return {
          ...newEntrant,
          productions: Object.values(newEntrant.productions),
          report_new_entrant_emission: Object.values(
            newEntrant.report_new_entrant_emission,
          ),
        };
      },
      fields: (reportData: ReportData) => {
        const newEntrant = reportData.report_new_entrant[0];
        return reportNewEntrantFields(
          Object.values(newEntrant.productions),
          Object.values(newEntrant.report_new_entrant_emission),
        );
      },
    },
    {
      title: "Operation Emission Summary",
      condition: (reportData: ReportData) =>
        isLFO && !!reportData.operation_emission_summary,
      getData: (reportData: ReportData) =>
        reportData.operation_emission_summary,
      fields: () => operationEmissionSummaryFields,
    },
    {
      title: "Compliance Summary",
      condition: (reportData: ReportData) =>
        !isEIO && !isReportingOnly && !!reportData.report_compliance_summary,
      getData: (reportData: ReportData) => reportData.report_compliance_summary,
      fields: (reportData: ReportData) =>
        complianceSummaryFields(reportData.report_compliance_summary?.products),
      renderChildren: (reportData: ReportData) =>
        reportData.report_compliance_summary
          ?.emissions_attributable_for_compliance_totals &&
        renderComplianceBreakdown(
          reportData.report_compliance_summary,
          reportData.reporting_year,
        ),
    },
  ];
  return (
    <>
      {sectionConfigs.map((section) => {
        if (section.condition && !section.condition(data)) return null;
        if (section.render)
          return (
            <div
              key={section.title}
              id={section.id ?? section.title.toLowerCase().replace(" ", "-")}
            >
              {section.render()}
            </div>
          );

        const sectionData = section.getData!(data);
        const sectionFields = section.fields ? section.fields(data) : [];

        return (
          <div
            key={section.title}
            id={section.id ?? section.title.toLowerCase().replace(" ", "-")}
          >
            <SectionReview
              title={section.title}
              data={sectionData}
              fields={sectionFields}
              reportingYear={data.reporting_year}
            >
              {section.renderChildren?.(data)}
            </SectionReview>
          </div>
        );
      })}
    </>
  );
};
