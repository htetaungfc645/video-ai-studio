"use client";
import ToolCard from "@/components/ToolCard";

const TOOLS = [
  { id: "import",     icon: "🔗", name: "Source Importer",  desc: "YouTube / URL extract",   color: "bg-blue-500/20" },
  { id: "asr",        icon: "🎙️", name: "Speech-to-Text",   desc: "Whisper ASR",             color: "bg-emerald-500/20" },
  { id: "scene",      icon: "🎬", name: "Scene Detection",  desc: "Auto keyframes",          color: "bg-pink-500/20" },
  { id: "script",     icon: "📝", name: "Script & Summary", desc: "AI plot summarizer",      color: "bg-amber-500/20" },
  { id: "tts",        icon: "🔊", name: "Text-to-Speech",   desc: "Voiceover / cloning",     color: "bg-cyan-500/20" },
  { id: "edit",       icon: "✂️", name: "Auto Edit",        desc: "FFmpeg render + safe",    color: "bg-violet-500/20" },
  { id: "caption",    icon: "💬", name: "Captions",         desc: "Auto subtitle burn",      color: "bg-rose-500/20" },
  { id: "seo",        icon: "🚀", name: "SEO & Thumbnail",  desc: "Title / desc / thumb",    color: "bg-lime-500/20" },
];

export default function Home() {
  return (
    <div>
      <h1 className="text-3xl font-bold mb-2">Dashboard</h1>
      <p className="text-slate-400 mb-8">Choose a tool to begin</p>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {TOOLS.map((t) => <ToolCard key={t.id} {...t} />)}
      </div>
    </div>
  );
}