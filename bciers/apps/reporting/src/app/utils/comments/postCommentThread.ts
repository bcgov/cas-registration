import { actionHandler } from "@bciers/actions";

async function postCommentThread(
  reportVersionId: number,
  comment: string,
  facilityReportId?: number,
) {
  const endpoint = `reporting/v2/report-version/${reportVersionId}/threads`;
  const pathToRevalidate = `reports/${reportVersionId}/`;
  const response = await actionHandler(endpoint, "POST", pathToRevalidate, {
    body: JSON.stringify({
      facility_report_id: facilityReportId,
      comment: comment,
    }),
  });

  return response;
}

export default postCommentThread;
