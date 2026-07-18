// import axios from "axios";

// const API_BASE = "http://127.0.0.1:8000"; // backend URL

// export const analyzeCode = async (code) => {
//   const res = await axios.post(`${API_BASE}/analyze`, {
//     language: "python",
//     code,
//   });
//   return res.data;
// };

// export const optimizeCode = async (code) => {
//   const res = await axios.post(`${API_BASE}/optimize`, { code });
//   return res.data;
// };




import axios from "axios";

// Analyze code (single file/string)
export const analyzeCode = async (code) => {
  const res = await axios.post("/api/analyze", {
    language: "python",
    code,
  });
  return res.data;
};

// Optimize code (single file/string)
export const optimizeCode = async (code) => {
  const res = await axios.post("/api/optimize", { code });
  return res.data;
};

// Automate test (project zip upload)
export const automateTest = async (file) => {
  const formData = new FormData();
  formData.append("zip_file", file);
  const res = await axios.post("/api/automate-test", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });
  return res.data;
};
