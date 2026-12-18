import "./globals.css";
import Navbar from "@/components/Navbar";

export const metadata = { title: "Video AI Studio" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen bg-[#0A0E1A] text-slate-100">
        <Navbar />
        <main className="max-w-7xl mx-auto p-6">{children}</main>
      </body>
    </html>
  );
}