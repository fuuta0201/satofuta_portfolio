import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { expect, test } from "@playwright/test";

declare global {
  interface Window {
    __WEB_VITALS__?: Record<string, number>;
  }
}

const webVitalsSource = readFileSync(
  resolve("node_modules", "web-vitals", "dist", "web-vitals.iife.js"),
  "utf8",
);

test("固定interactionのWeb Vitalsが予算内に収まる", async ({ page }) => {
  const cdp = await page.context().newCDPSession(page);
  await cdp.send("Network.enable");
  await cdp.send("Network.emulateNetworkConditions", {
    offline: false,
    latency: 150,
    downloadThroughput: 200_000,
    uploadThroughput: 93_750,
    connectionType: "cellular4g",
  });
  await cdp.send("Emulation.setCPUThrottlingRate", { rate: 4 });

  await page.addInitScript({
    content: `${webVitalsSource}
      window.__WEB_VITALS__ = {};
      const report = (metric) => {
        window.__WEB_VITALS__[metric.name] = metric.value;
      };
      webVitals.onCLS(report, { reportAllChanges: true });
      webVitals.onINP(report, { reportAllChanges: true });
      webVitals.onLCP(report, { reportAllChanges: true });`,
  });

  await page.goto("/");
  await page.getByRole("link", { name: /Explore profile/ }).click();
  await page.waitForFunction(
    () =>
      typeof window.__WEB_VITALS__?.CLS === "number" &&
      typeof window.__WEB_VITALS__?.INP === "number" &&
      typeof window.__WEB_VITALS__?.LCP === "number",
  );

  const metrics = await page.evaluate(() => window.__WEB_VITALS__!);
  console.log(
    `Web Vitals: CLS=${metrics.CLS}, INP=${metrics.INP}ms, LCP=${metrics.LCP}ms`,
  );
  expect(metrics.CLS).toBeLessThanOrEqual(0.1);
  expect(metrics.INP).toBeLessThanOrEqual(200);
  expect(metrics.LCP).toBeLessThanOrEqual(2_500);
});
