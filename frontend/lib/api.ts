import axios from "axios";

export const API = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000",
});

API.interceptors.request.use((cfg) => {
  const t = typeof window !== "undefined" && localStorage.getItem("token");
  if (t) cfg.headers.Authorization = `Bearer ${t}`;
  return cfg;
});

export async function uploadTool(tool: string, file: File) {
  const fd = new FormData();
  fd.append("file", file);
  const r = await API.post(`/api/${tool}`, fd, {
    headers: { "Content-Type": "multipart/form-data" },
    onUploadProgress: (p) => console.log("upload %", (p.loaded * 100) / (p.total || 1)),
  });
  return r.data;
}