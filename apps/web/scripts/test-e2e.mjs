import { spawn, spawnSync } from "node:child_process";
import { setTimeout as delay } from "node:timers/promises";
import { fileURLToPath } from "node:url";
import path from "node:path";

const appDirectory = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const serverUrl = "http://127.0.0.1:3100";
const nextCli = path.join(appDirectory, "node_modules", "next", "dist", "bin", "next");
const playwrightCli = path.join(appDirectory, "node_modules", "@playwright", "test", "cli.js");

async function isServerReady() {
  try {
    const response = await fetch(serverUrl, { signal: AbortSignal.timeout(1500) });
    return response.ok;
  } catch {
    return false;
  }
}

async function waitForServer(server) {
  const deadline = Date.now() + 120_000;
  while (Date.now() < deadline) {
    if (await isServerReady()) return;
    if (server.exitCode !== null || server.signalCode !== null) {
      throw new Error(`Next.js test server exited before becoming ready (${server.exitCode}).`);
    }
    await delay(500);
  }
  throw new Error("Timed out waiting for the Next.js test server to become ready.");
}

async function waitForExit(child) {
  if (child.exitCode !== null || child.signalCode !== null) return child.exitCode ?? 1;
  return new Promise((resolve, reject) => {
    child.once("error", reject);
    child.once("exit", (code, signal) => resolve(code ?? (signal ? 1 : 0)));
  });
}

async function stopServer(server) {
  if (server.exitCode !== null || server.signalCode !== null) return;
  if (process.platform === "win32") {
    spawnSync("taskkill.exe", ["/PID", String(server.pid), "/T", "/F"], { stdio: "ignore" });
  } else {
    server.kill("SIGTERM");
  }
  await Promise.race([waitForExit(server).catch(() => undefined), delay(5000)]);
  if (server.exitCode === null && server.signalCode === null) server.kill("SIGKILL");
}

let ownedServer;
try {
  if (!(await isServerReady())) {
    ownedServer = spawn(
      process.execPath,
      [nextCli, "dev", "--hostname", "127.0.0.1", "--port", "3100"],
      { cwd: appDirectory, stdio: "inherit" },
    );
    await waitForServer(ownedServer);
  }

  const runner = spawn(process.execPath, [playwrightCli, "test", ...process.argv.slice(2)], {
    cwd: appDirectory,
    env: { ...process.env, ARCHIE_E2E_SERVER_READY: "1" },
    stdio: "inherit",
  });
  process.exitCode = await waitForExit(runner);
} catch (error) {
  console.error(error instanceof Error ? error.message : error);
  process.exitCode = 1;
} finally {
  if (ownedServer) await stopServer(ownedServer);
}
