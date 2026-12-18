import Link from "next/link";

type Props = { id: string; icon: string; name: string; desc: string; color: string };

export default function ToolCard({ id, icon, name, desc, color }: Props) {
  return (
    <Link href={`/tools/${id}`}
      className="group p-5 rounded-2xl bg-slate-900 border border-slate-800 hover:border-violet-500/50 transition-all hover:shadow-[0_0_24px_rgba(124,58,237,0.15)]">
      <div className={`w-12 h-12 rounded-xl flex items-center justify-center text-2xl ${color}`}>
        {icon}
      </div>
      <h3 className="mt-4 font-semibold">{name}</h3>
      <p className="text-sm text-slate-400 mt-1">{desc}</p>
    </Link>
  );
}