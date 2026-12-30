import { useState } from 'react';
import { downloadReport } from '../model/export';
import type { PlaytestModel } from '../model/usePlaytest';

export function ReportActions({ beta }: { beta: PlaytestModel }) {
  const [status, setStatus] = useState('');

  async function copy() {
    try {
      await navigator.clipboard.writeText(beta.report);
      setStatus('Copied');
    } catch { setStatus('Select and copy the report above.'); }
  }

  function download() {
    downloadReport(beta.report);
    setStatus('Report prepared for download. Share only if you choose.');
  }

  return (
    <>
      <textarea aria-label="Local playtest report" readOnly rows={5} value={beta.report} />
      <div className="beta-actions">
        <button className="text-btn" disabled={!beta.rounds} onClick={copy}>Copy report</button>
        <button className="text-btn" disabled={!beta.rounds} onClick={download}>Download report</button>
        <button className="text-btn" onClick={beta.stop}>End and clear</button>
      </div>
      <span role="status">{status}</span>
    </>
  );
}
