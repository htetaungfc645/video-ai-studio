import { create } from "zustand";

type S = {
  credits: number;
  user: { email: string; is_pro: boolean } | null;
  setAuth: (t: string, c: number, e: string) => void;
};

export const useStore = create<S>((set) => ({
  credits: 0,
  user: null,
  setAuth: (t, c, e) => {
    localStorage.setItem("token", t);
    set({ credits: c, user: { email: e, is_pro: false } });
  },
}));