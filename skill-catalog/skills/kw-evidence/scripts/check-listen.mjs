#!/usr/bin/env node
// Read-only preflight check shared by every Kiword Listen skill that reads
// meetings. It mirrors the state detection of the Listen MCP server
// (`get_app_status`) without modifying anything on disk.
// Prints one JSON object to stdout and always exits 0 so the calling agent
// decides what to do from "status".

import { existsSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";

const APP_IDENTIFIER = "app.kiword.listen";
const APP_DIR_NAME = "Listen";
const APP_DIR_ENV = "KIWORD_LISTEN_APP_DIR";
const APP_EXECUTABLES = ["Listen.exe", "kiword-listen-mcp-server.exe"];

const GUIDANCE = {
  installCommand: "winget install --id Kiword.Listen -e",
  downloadUrl: "https://www.kiword.app/listen",
  releaseUrl: "https://github.com/KiwordApp/KiwordListen/releases/latest",
  setupUrl: "https://www.kiword.app/support/kiword-listen",
  mcpCommand: "npx -y @kiwordapp/listen-mcp@latest",
};

/** Look for one of the given executable names in PATH without spawning a process. */
function isOnPath(names) {
  const pathValue = process.env.PATH || process.env.Path || "";
  const separator = process.platform === "win32" ? ";" : ":";
  const directories = pathValue.split(separator).filter(Boolean);
  return directories.some((directory) => names.some((name) => existsSync(join(directory, name))));
}

/** Install directory of the desktop app, matching the MCP server's default_app_dir. */
function resolveAppDir() {
  if (process.env[APP_DIR_ENV]) {
    return { dir: process.env[APP_DIR_ENV], source: `env:${APP_DIR_ENV}` };
  }
  const localAppData = process.env.LOCALAPPDATA || join(homedir(), "AppData", "Local");
  return { dir: join(localAppData, APP_DIR_NAME), source: "default" };
}

/** Database path of the desktop app, matching the MCP server's resolve_db_path. */
function resolveDbPath() {
  const appData = process.env.APPDATA || join(homedir(), "AppData", "Roaming");
  return join(appData, APP_IDENTIFIER, "listen.db");
}

/**
 * Detect the outdated database the MCP server refuses: a `people` table without
 * `is_system`. Returns null when the check cannot run (no node:sqlite, busy or
 * locked database) so the caller can skip it instead of blocking the skill.
 */
async function schemaIsOld(dbPath) {
  try {
    const { DatabaseSync } = await import("node:sqlite");
    const database = new DatabaseSync(dbPath, { readOnly: true });
    try {
      const table = database
        .prepare(
          "SELECT EXISTS(SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'people') AS hasPeople",
        )
        .get();
      if (!table || !table.hasPeople) return false;
      const column = database
        .prepare(
          "SELECT EXISTS(SELECT 1 FROM pragma_table_info('people') WHERE name = 'is_system') AS hasIsSystem",
        )
        .get();
      return column ? !column.hasIsSystem : false;
    } finally {
      database.close();
    }
  } catch {
    return null;
  }
}

async function main() {
  const result = {
    check: "kiword-listen-preflight",
    platform: process.platform,
    status: "unsupported_platform",
    next: "stop",
    message: "",
    appInstalled: false,
    appDir: null,
    appDirSource: null,
    appSignals: [],
    databasePath: null,
    databaseFound: false,
    schemaCheck: "skipped",
    tools: { winget: false, npx: false },
    guidance: GUIDANCE,
  };

  if (process.platform !== "win32") {
    result.message = "Kiword Listen requires Windows 10/11; this machine is not Windows.";
    return result;
  }

  const { dir, source } = resolveAppDir();
  const dbPath = resolveDbPath();
  result.appDir = dir;
  result.appDirSource = source;
  result.databasePath = dbPath;
  result.appSignals = APP_EXECUTABLES.filter((name) => existsSync(join(dir, name)));
  result.appInstalled = result.appSignals.length > 0;
  result.databaseFound = existsSync(dbPath);
  result.tools.winget = isOnPath(["winget.exe", "winget.cmd", "winget"]);
  result.tools.npx = isOnPath(["npx.cmd", "npx.exe", "npx"]);

  if (!result.databaseFound) {
    if (result.appInstalled) {
      result.status = "db_missing";
      result.next = "open_app_once";
      result.message =
        `Kiword Listen is installed but ${dbPath} does not exist yet. ` +
        "Open Kiword Listen once so it creates its data, then retry.";
    } else {
      result.status = "app_missing";
      result.next = "install_app";
      result.message = "Kiword Listen is not installed. Install it, open it once, then retry.";
    }
    return result;
  }

  const schemaOld = await schemaIsOld(dbPath);
  result.schemaCheck = schemaOld === null ? "skipped" : "checked";
  if (schemaOld === true) {
    result.status = "schema_old";
    result.next = "update_app";
    result.message =
      "listen.db was created by an older Kiword Listen build. Update Kiword Listen, " +
      "open it once so it migrates the database, then retry.";
    return result;
  }

  result.status = "ready";
  result.next = "continue";
  result.message = "Kiword Listen is installed and listen.db is ready.";
  return result;
}

try {
  const result = await main();
  process.stdout.write(`${JSON.stringify(result, null, 2)}\n`);
} catch (error) {
  const fallback = {
    check: "kiword-listen-preflight",
    platform: process.platform,
    status: "error",
    next: "manual",
    message: error instanceof Error ? error.message : String(error),
    guidance: GUIDANCE,
  };
  process.stdout.write(`${JSON.stringify(fallback, null, 2)}\n`);
}
