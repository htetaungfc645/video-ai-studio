"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { API } from "@/lib/api";
import { useStore } from "@/lib/store";

export default function Login() {
  const [email, setEmail] = useState("");
  const [pw, setPw] = useState("");
  const [mode, setMode] = useState<"login" | "register">("login");
  const { setAuth } = useStore();
  const router = useRouter();

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    const { data } = await API.post(`/api/auth/${mode}`, { email, password: pw });
    setAuth(data.token, data.credits, email);
    router.push("/");
  };

  return (
    <div className="max-w-md mx-auto mt-16 p-8 rounded-2xl bg-slate-900 border border-slate-800">
      <h1 className="text-2xl font-bold mb-6 text-center">
        {mode === "login" ? "Welcome back" : "Create account"}
      </h1>
      <form onSubmit={submit} className="space-y-4">
        <input value={email} onChange={(e) => setEmail(e.target.value)}
               placeholder="Email" type="email" required
               className="w-full px-4 py-3 bg-slate-800 rounded-lg outline-none focus:ring-2 ring-violet-500" />
        <input value={pw} onChange={(e) => setPw(e.target.value)}
               placeholder="Password" type="password" required
               className="w-full px-4 py-3 bg-slate-800 rounded-lg outline-none focus:ring-2 ring-violet-500" />
        <button className="w-full py-3 rounded-lg bg-violet-600 hover:bg-violet-500 font-medium">
          {mode === "login" ? "Login" : "Register"}
        </button>
      </form>
      <button onClick={() => setMode(mode === "login" ? "register" : "login")}
              className="mt-4 text-sm text-slate-400 hover:text-white w-full">
        {mode === "login" ? "Need an account?" : "Have an account?"}
      </button>
    </div>
  );
}