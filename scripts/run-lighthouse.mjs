import { spawn } from "node:child_process";
import { resolve } from "node:path";
import { chromium } from "@playwright/test";

const executablePath = chromium.executablePath();
const browser = await chromium.launch({ executablePath, headless: true });
const browserVersion = browser.version();
await browser.close();

console.log(`Lighthouse browser: Chromium ${browserVersion}`);

const cliPath = resolve("node_modules", "@lhci", "cli", "src", "cli.js");
const child = spawn(
  process.execPath,
  [cliPath, "autorun", "--config=lighthouserc.cjs"],
  {
    env: { ...process.env, CHROME_PATH: executablePath },
    stdio: "inherit",
  },
);

child.on("error", (error) => {
  console.error(error);
  process.exitCode = 1;
});

child.on("exit", (code, signal) => {
  if (signal) {
    console.error(`Lighthouse terminated by signal: ${signal}`);
    process.exitCode = 1;
    return;
  }
  process.exitCode = code ?? 1;
});
