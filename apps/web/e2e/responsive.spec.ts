import { expect, test } from "@playwright/test";

test("workspace navigation remains usable without horizontal overflow", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: /a little more room/i })).toBeVisible();

  const viewportWidth = page.viewportSize()?.width ?? 0;
  const dimensions = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    document: document.documentElement.scrollWidth,
  }));
  expect(dimensions.document, `document wider than ${viewportWidth}px`).toBeLessThanOrEqual(
    dimensions.viewport,
  );

  const navigation = [
    ["Settings and privacy", /settings.*privacy/i],
    ["Integrations", /your services/i],
    ["Automation", /intentional.*actions only/i],
  ] as const;
  for (const [label, heading] of navigation) {
    await page.getByRole("button", { name: label }).click();
    await expect(page.getByRole("heading", { name: heading })).toBeVisible();
    await expect(page.getByRole("button", { name: label })).toHaveAttribute("aria-current", "page");
    const size = await page.evaluate(() => ({
      viewport: document.documentElement.clientWidth,
      document: document.documentElement.scrollWidth,
    }));
    expect(size.document, `${label} overflows viewport`).toBeLessThanOrEqual(size.viewport);
  }
});

test("skip link moves keyboard users to the main content", async ({ page }) => {
  await page.goto("/");
  await page.keyboard.press("Tab");
  const skipLink = page.getByRole("link", { name: "Skip to content" });
  await expect(skipLink).toBeFocused();
  await page.keyboard.press("Enter");
  await expect(page.locator("#main-content")).toBeFocused();
});
