import fs from "node:fs";
import path from "node:path";
import { readProviderConfig } from "../../../lib/provider-config";

export async function GET() {
  const provider = readProviderConfig();
  const codexAuth = fs.existsSync(path.join(process.env.HOME || "", ".codex", "auth.json"));
  return Response.json({ ok: true, ...provider, codexAuth });
}
