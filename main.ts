import { mkdirSync, readFileSync, writeFileSync } from "node:fs";

const line = "Join us: we ship agents that finish the work, not demos that start it.";
const out = "/output/entry.txt";

mkdirSync("/output", { recursive: true });

// Pass 1: write the entry line.
writeFileSync(out, line + "\n", "utf8");

// Pass 2: verify the artifact and rewrite it so the file is exact.
const written = readFileSync(out, "utf8");
writeFileSync(out, written === line + "\n" ? written : line + "\n", "utf8");
