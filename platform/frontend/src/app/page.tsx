import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import Dashboard from "./dashboard";

export const dynamic = "force-dynamic";

async function publishedCounts() {
  // This checkout keeps the generated catalogue two levels above the frontend.
  for (const path of ["../../README.md", "README.md"]) {
    try {
      const readme = await readFile(resolve(process.cwd(), path), "utf8");
      const m = readme.match(/## Status at a glance\r?\n\r?\n[^\r\n]+\r?\n[^\r\n]+\r?\n\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|\s*\*\*(\d+)\*\*\s*\|/);
      if (m) return { proved: Number(m[1]), disproved: Number(m[2]), open: Number(m[3]) };
    } catch {
      // A standalone frontend may not include the checkout. Never guess counts.
    }
  }
  return null;
}

export default async function Page() {
  return <Dashboard published={await publishedCounts()} />;
}
