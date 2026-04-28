import fs from "node:fs";
import path from "node:path";
import Dashboard from "../components/dashboard";
import { readProviderConfig } from "../lib/provider-config";

export default function Page() {
  const provider = readProviderConfig();
  const codexAuth = fs.existsSync(path.join(process.env.HOME || "", ".codex", "auth.json"));

  return <Dashboard initialStatus={{ ...provider, codexAuth }} />;
}
