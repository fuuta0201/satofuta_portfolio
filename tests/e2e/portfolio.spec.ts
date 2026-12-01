import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";

test("公開routeをJavaScriptに依存せず巡回できる", async ({ page }) => {
  await page.goto("/");
  await expect(
    page.getByRole("heading", { level: 1, name: /FUTA.*SATO/ }),
  ).toBeVisible();
  await expect(
    page.getByRole("heading", { level: 2, name: "Webを、考えて、つくる。" }),
  ).toBeVisible();

  await page.getByRole("link", { name: "Works", exact: true }).click();
  await expect(page).toHaveURL(/\/works\/?$/);
  await expect(
    page.getByRole("heading", { level: 1, name: "WORKS." }),
  ).toBeVisible();
  await expect(page.locator("article")).toHaveCount(4);

  const github = page.getByRole("link", {
    name: "GitHub — Futa SatoのGitHubプロフィール（新しいタブで開く）",
  });
  await expect(github).toHaveAttribute("target", "_blank");
  await expect(github).toHaveAttribute("rel", "noreferrer");
});

test("mobileを含むviewportで横方向へoverflowしない", async ({ page }) => {
  await page.goto("/works");
  const overflow = await page.evaluate(
    () => document.documentElement.scrollWidth - window.innerWidth,
  );
  expect(overflow).toBeLessThanOrEqual(1);
});

test("reduced motionではsmooth scrollを無効化する", async ({
  page,
}, testInfo) => {
  test.skip(testInfo.project.name !== "chromium-reduced-motion");
  await page.goto("/");
  await expect(page.locator("html")).toHaveCSS("scroll-behavior", "auto");
});

test("keyboardでskip linkと主要navigationへ移動できる", async ({
  page,
}, testInfo) => {
  test.skip(testInfo.project.name !== "chromium");
  await page.goto("/");
  await page.keyboard.press("Tab");
  await expect(page.getByRole("link", { name: "本文へ移動" })).toBeFocused();
  await page.keyboard.press("Tab");
  await expect(
    page.getByRole("link", { name: "FS — Futa Sato トップへ" }),
  ).toBeFocused();
});

test("画像取得失敗時も作品情報と予約領域を保つ", async ({ page }, testInfo) => {
  test.skip(testInfo.project.name !== "chromium");
  await page.route("**/images/works/*.png", (route) => route.abort());
  await page.goto("/works");

  const freestyle = page.locator("#freestyle");
  await expect(
    freestyle.getByRole("heading", { name: "Freestyle 栁屋商会" }),
  ).toBeVisible();
  await expect(
    freestyle.getByRole("link", { name: /公開サイト/ }),
  ).toBeVisible();
  const media = await freestyle.locator(".work-media").boundingBox();
  expect(media?.height).toBeGreaterThan(0);
});

test("代表routeに自動検出可能なaccessibility違反がない", async ({
  page,
}, testInfo) => {
  test.skip(testInfo.project.name !== "chromium");

  for (const route of ["/", "/works"]) {
    await page.goto(route);
    const results = await new AxeBuilder({ page }).analyze();
    expect(results.violations).toEqual([]);
  }
});
