"use client";
import { useState } from "react";
import { useParams } from "next/navigation";
import UploadZone from "@/components/UploadZone";
import { uploadTool } from "@/lib/api";
import { useStore } from "@/lib/store";

export default function ToolPage() {
  const { id } = useParams<{ id: string }>();
  const [progress, setProgress] = useState(0);
  const [result, setResult] = useState<any>(null);
  const [err, setErr] = useState("");

  const run = async (file: File) => {
    setErr(""); setResult(null); setProgress(10);
    try {
      const data = await uploadTool(id, file);
      setProgress(100);
      setResult(data);
    } catch (e: any) {
      setErr(e.response?.data?.detail || e.message);
    }
  };

  return (
    <div className="max-w-2xl">
      <h1 className="text-2xl font-bold mb-6 capitalize">{id.replace("-", " ")}</h1>

      <UploadZone onFile={run} />

      {progress > 0 && progress < 100 && (
        <div className="mt-6">
          <div className="h-2 bg-slate-800 rounded-full overflow-hidden">
            <div className="h-full bg-gradient-to-r from-violet-500 to-cyan-400 transition-all"
                 style={{ width: `${progress}%` }} />
          </div>
          <p className="text-sm text-slate-400 mt-2">Processing… {progress}%</p>
        </div>
      )}

      {err && <p className="mt-6 text-red-400">❌ {err}</p>}

      {result && (
        <div className="mt-6 p-5 bg-slate-900 rounded-2xl border border-slate-800">
          <h3 className="font-semibold mb-2">✅ Result</h3>
          <pre className="text-xs overflow-auto max-h-96 text-slate-300">
            {JSON.stringify(result, null, 2)}
          </pre>
        </div>
      )}
    </div>
  );
}