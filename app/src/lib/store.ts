// Personal data stays on this device (localStorage). No accounts, no server.
import { useSyncExternalStore } from "react";

export interface Personal {
  v: 1;
  met: Record<string, string>; // entry id -> ISO date first marked
  saved: Record<string, string>; // entry id -> ISO date saved
  days: string[]; // YYYY-MM-DD days the atlas was opened
  quiz: Record<string, { right: number; total: number }>; // by day
  welcomed: boolean;
  dark: boolean | null; // null = follow the device
  lastVisit: string | null;
  greetingDismissed: string | null;
}

const KEY = "shimshal-atlas:v1";
const blank = (): Personal => ({ v: 1, met: {}, saved: {}, days: [], quiz: {}, welcomed: false, dark: null, lastVisit: null, greetingDismissed: null });

function read(): Personal {
  try {
    const raw = localStorage.getItem(KEY);
    if (!raw) return blank();
    const p = JSON.parse(raw);
    return { ...blank(), ...p, v: 1 };
  } catch {
    return blank();
  }
}

let state: Personal = typeof localStorage === "undefined" ? blank() : read();
const subs = new Set<() => void>();
export function update(fn: (p: Personal) => Personal) {
  state = fn(state);
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* storage full or blocked: keep in memory */ }
  subs.forEach((s) => s());
}
export const getPersonal = () => state;
export function usePersonal(): Personal {
  return useSyncExternalStore((cb) => { subs.add(cb); return () => subs.delete(cb); }, () => state, () => state);
}

export const today = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;

export function toggle(kind: "met" | "saved", id: string) {
  update((p) => {
    const m = { ...p[kind] };
    if (m[id]) delete m[id]; else m[id] = new Date().toISOString();
    return { ...p, [kind]: m };
  });
}

/** Called once per launch. Returns days since the previous visit (null on first visit). */
export function recordVisit(): number | null {
  const prev = state.lastVisit;
  const t = today();
  update((p) => ({ ...p, lastVisit: t, days: p.days.includes(t) ? p.days : [...p.days, t].slice(-400) }));
  if (!prev) return null;
  return Math.round((Date.parse(t) - Date.parse(prev)) / 864e5);
}

export function recordQuiz(right: boolean) {
  const t = today();
  update((p) => {
    const q = p.quiz[t] || { right: 0, total: 0 };
    return { ...p, quiz: { ...p.quiz, [t]: { right: q.right + (right ? 1 : 0), total: q.total + 1 } } };
  });
}

export function exportBackup(): string {
  return JSON.stringify({ app: "shimshal-atlas", exported: new Date().toISOString(), data: state }, null, 1);
}
export function importBackup(text: string): boolean {
  try {
    const j = JSON.parse(text);
    if (j.app !== "shimshal-atlas" || !j.data) return false;
    update(() => ({ ...blank(), ...j.data, v: 1 }));
    return true;
  } catch {
    return false;
  }
}
export function clearAll() { update(() => ({ ...blank(), welcomed: true })); }
