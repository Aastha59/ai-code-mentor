import { LightAsync as SyntaxHighlighter } from "react-syntax-highlighter";
import { dracula } from "react-syntax-highlighter/dist/esm/styles/hljs";
import ScoreChart from "./ScoreChart";

export default function ResultsPanel({ result }) {
  if (!result) return null;
  return (
    <div>
      <h3>Overall Score: {result.score.overall} / 10</h3>
      <ScoreChart breakdown={result.score.breakdown} />

      <h4>Compatibility Issues</h4>
      <ul>
        {result.compatibility.issues?.map((i, idx) => (
          <li key={idx}>{i}</li>
        ))}
      </ul>

      <h4>Formatted Code</h4>
      <SyntaxHighlighter language="python" style={dracula}>
        {result.formatted_code}
      </SyntaxHighlighter>

      <h4>Refactor Suggestion</h4>
      <SyntaxHighlighter language="python" style={dracula}>
        {result.refactor_suggestion || "# (No LLM suggestion)"}
      </SyntaxHighlighter>

      <h4>Test Summary</h4>
      <pre>{JSON.stringify(result.tests.summary, null, 2)}</pre>

      <h4>Generated Test Code</h4>
      <SyntaxHighlighter language="python" style={dracula}>
        {result.tests.generated_test}
      </SyntaxHighlighter>
    </div>
  );
}
