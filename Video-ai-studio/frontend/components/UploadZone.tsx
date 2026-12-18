"use client";
import { useState, useRef } from "react";

type Props = { onFile: (f: File) => void; accept?: string; label?: string };

export default function UploadZone({ onFile, accept = "video/*", label }: Props) {
  const [drag, setDrag] = useState(false);
  const ref = useRef<HTMLInputElement>(null);

  const handle = (f?: File) => { if (f) onFile(f); };

  return (
    <div
      onDragOver={(e) => { e.preventDefault(); setDrag(true); }}
      onDragLeave={() => setDrag(false)}
      onDrop={(e) => { e.preventDefault(); setDrag(false); handle(e.dataTransfer.files[0]); }}
      onClick={() => ref.current?.click()}
      className={`cursor-pointer border-2 border-dashed rounded-2xl p-12 text-center transition
        ${drag ? "border-violet-500 bg-violet-500/10" : "border-slate-700 hover:border-violet-500/50"}`}>
      <p className="text-4xl mb-3">📤</p>
      <p className="font-medium">{label || "Drag & drop or click to upload"}</p>
      <p className="text-sm text-slate-500 mt-1">MP4, MOV, MP3, WAV — max 500MB</p>
      <input ref={ref} type="file" accept={accept} hidden
             onChange={(e) => handle(e.target.files?.[0])} />
    </div>
  );
}