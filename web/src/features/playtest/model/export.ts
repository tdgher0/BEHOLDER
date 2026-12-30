/** A small, local-only JSON download. No upload or external navigation. */
export function downloadReport(report: string) {
  const anchor = document.createElement('a');
  anchor.href = 'data:application/json;charset=utf-8,' + encodeURIComponent(report + '\n');
  anchor.download = 'beholder-playtest.json';
  document.body.append(anchor);
  anchor.click();
  anchor.remove();
}
