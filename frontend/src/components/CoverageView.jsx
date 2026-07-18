export default function CoverageView({ coverage }) {
  if (!coverage) return null;
  return (
    <div className="mt-6">
      <h2 className="font-semibold text-lg">Coverage Report</h2>
      <table className="table-auto w-full bg-white">
        <thead>
          <tr>
            <th>File</th>
            <th>Covered Lines</th>
            <th>Missing Lines</th>
          </tr>
        </thead>
        <tbody>
          {Object.entries(coverage).map(([file, data]) =>
            <tr key={file}>
              <td>{file}</td>
              <td>{data.covered.join(", ")}</td>
              <td className="text-red-500">{data.missing.join(", ")}</td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}
