import { spawn } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const schemaPath = path.resolve(__dirname, "../schemas/concepts.schema.json");
const repoRoot = path.resolve(__dirname, "../..");

export async function generateConceptsWithCodex({ genres, count, providerConfig }) {
  const prompt = [
    "You are generating Fortnite / UEFN map business concepts.",
    "Return ONLY JSON matching the schema.",
    "No prose, no markdown, no code fences.",
    "Focus on the article strategy: retention, social mechanics, monetization, repeatable volume, and fast build complexity.",
    `Generate ${count} concepts across these genres: ${genres.join(", ") || "mixed"}.`,
    "For each concept include realistic retention hooks, social mechanics, progression systems, and monthly player estimates.",
  ].join("\n");

  const args = [
    "exec",
    "--model",
    providerConfig.model,
    "--sandbox",
    "read-only",
    "--skip-git-repo-check",
    "--cd",
    repoRoot,
    "--output-schema",
    schemaPath,
    "-",
  ];

  const { stdout, stderr } = await runCodex(args, prompt);
  const output = extractJsonPayload(stdout, stderr);
  const parsed = JSON.parse(output);
  return {
    concepts: parsed.concepts || [],
    rawStdout: stdout.trim(),
    stderr: stderr?.trim() || "",
  };
}

function runCodex(args, stdinText) {
  return new Promise((resolve, reject) => {
    const child = spawn("codex", args, {
      cwd: repoRoot,
      env: process.env,
      stdio: ["pipe", "pipe", "pipe"],
    });

    let stdout = "";
    let stderr = "";
    let finished = false;
    const timeout = setTimeout(() => {
      if (finished) return;
      finished = true;
      child.kill("SIGTERM");
      reject(new Error("Codex generation timed out"));
    }, 120000);

    child.stdout.on("data", (chunk) => {
      stdout += chunk.toString();
    });
    child.stderr.on("data", (chunk) => {
      stderr += chunk.toString();
    });
    child.on("error", (error) => {
      if (finished) return;
      finished = true;
      clearTimeout(timeout);
      reject(error);
    });
    child.on("close", (code) => {
      if (finished) return;
      finished = true;
      clearTimeout(timeout);
      if (code !== 0) {
        reject(new Error(`Codex exited with code ${code}: ${stderr || stdout}`));
        return;
      }
      resolve({ stdout, stderr });
    });

    child.stdin.write(stdinText);
    child.stdin.end();
  });
}

function extractJsonPayload(stdout, stderr) {
  const candidates = [stdout, stderr].filter(Boolean).map((value) => value.trim()).filter(Boolean);
  for (const candidate of candidates) {
    if (candidate.startsWith("{") && candidate.endsWith("}")) return candidate;
    const first = candidate.indexOf("{");
    const last = candidate.lastIndexOf("}");
    if (first !== -1 && last !== -1 && last > first) {
      const slice = candidate.slice(first, last + 1);
      try {
        JSON.parse(slice);
        return slice;
      } catch {}
    }
    const lines = candidate.split(/\r?\n/).map((line) => line.trim()).filter(Boolean);
    for (const line of lines) {
      if (!line.startsWith("{") || !line.endsWith("}")) continue;
      try {
        JSON.parse(line);
        return line;
      } catch {}
    }
  }
  throw new Error("Codex did not return a parseable JSON payload");
}
