export default function HistoryPage() {
  const sampleHistory = [
    { id: 1, tool: 'ASR', filename: 'podcast_ep1.mp4', status: 'Completed', date: '2026-12-17' },
    { id: 2, tool: 'SEO', filename: 'tutorial_intro.mp4', status: 'Completed', date: '2026-12-16' },
  ];

  return (
    <div>
      <h1 className="text-2xl font-bold mb-6">Processing History</h1>
      <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden">
        <table className="w-full text-left text-sm">
          <thead className="bg-slate-800 text-slate-300">
            <tr>
              <th className="p-4">Tool</th>
              <th className="p-4">File</th>
              <th className="p-4">Status</th>
              <th className="p-4">Date</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800">
            {sampleHistory.map((item) => (
              <tr key={item.id}>
                <td className="p-4 font-medium">{item.tool}</td>
                <td className="p-4 text-slate-400">{item.filename}</td>
                <td className="p-4 text-emerald-400">{item.status}</td>
                <td className="p-4 text-slate-400">{item.date}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
