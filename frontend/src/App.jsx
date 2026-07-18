import { useState } from "react";
import { automateTest } from "./api";
import CoverageView from "./components/CoverageView";

export default function App() {
  const [zipFile, setZipFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">AI Code Mentor Professional</h1>
      <input type="file" accept=".zip"
        onChange={e => setZipFile(e.target.files[0])} />
      <button
        className="btn btn-primary ml-2"
        disabled={!zipFile || loading}
        onClick={async () => {
          setLoading(true);
          const res = await automateTest(zipFile);
          setResult(res);
          setLoading(false);
        }}>
        {loading ? "Analyzing..." : "Upload & Analyze Project"}
      </button>
      {result && (
        <>
          <CoverageView coverage={result.coverage} />
          <h2 className="mt-6 font-semibold text-lg">AI Review</h2>
          <pre className="bg-gray-100 p-4">{result.llm_review}</pre>
          {/* Optionally render file-by-file issues, tests, etc. */}
        </>
      )}
    </div>
  );
}
