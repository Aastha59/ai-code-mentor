import { useState } from "react";

export default function CodeEditor({ onSubmit }) {
  const [code, setCode] = useState(`def add(a, b):
    return a + b
def divide(a, b):
    return a / b`);

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(code);
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: "20px" }}>
      <textarea
        rows={10}
        value={code}
        onChange={(e) => setCode(e.target.value)}
        style={{
          width: "100%",
          fontFamily: "monospace",
          fontSize: "14px",
          padding: "10px",
        }}
      />
      <button type="submit" style={{ marginTop: "10px", padding: "8px 12px" }}>
        Analyze Code
      </button>
    </form>
  );
}
