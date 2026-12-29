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

test("primary views retain clear landmarks, headings, and named controls", async ({ page }) => {
  await page.goto("/");
  const views = ["Conversation", "Settings and privacy", "Integrations", "Automation"];

  for (const view of views) {
    if (view !== "Conversation") {
      await page.getByRole("button", { name: view }).click();
    }

    await expect(page.getByRole("main")).toBeVisible();
    await expect(page.getByRole("navigation", { name: "Primary navigation" })).toBeVisible();
    await expect(page.getByRole("heading", { level: 1 })).toHaveCount(1);

    const unnamedButtons = await page.getByRole("button").evaluateAll((buttons) =>
      buttons
        .filter((button) => {
          const style = window.getComputedStyle(button);
          const visible = style.display !== "none" && style.visibility !== "hidden";
          return visible && !button.getAttribute("aria-label") && !button.textContent?.trim();
        })
        .map((button) => button.outerHTML),
    );
    expect(unnamedButtons, `${view} has unnamed visible buttons`).toEqual([]);
  }
});

test("initial page does not request third-party resources", async ({ page }) => {
  const remoteRequests: string[] = [];
  page.on("request", (request) => {
    if (new URL(request.url()).origin !== "http://127.0.0.1:3100") {
      remoteRequests.push(request.url());
    }
  });

  await page.goto("/");
  await expect(page.getByRole("heading", { name: /a little more room/i })).toBeVisible();
  expect(remoteRequests).toEqual([]);

  const timing = await page.evaluate(() => {
    const navigation = performance.getEntriesByType("navigation")[0] as PerformanceNavigationTiming;
    return {
      responseStart: navigation.responseStart,
      domContentLoaded: navigation.domContentLoadedEventEnd,
    };
  });
  test.info().annotations.push({
    type: "local navigation timing",
    description: `Response start ${Math.round(timing.responseStart)} ms, DOMContentLoaded ${Math.round(timing.domContentLoaded)} ms in test server. This is a development-server observation, not a production performance budget.`,
  });
});

test("cancel response restores the prompt and labels the result incomplete", async ({ page }) => {
  let releaseResponse: (() => void) | undefined;
  const responseGate = new Promise<void>((resolve) => {
    releaseResponse = resolve;
  });
  await page.route("http://127.0.0.1:8000/api/v1/status", (route) =>
    route.fulfill({
      json: { readiness: { status: "ready", checks: { inference: "configured_unverified" } } },
    }),
  );
  await page.route("http://127.0.0.1:8000/api/v1/sessions", (route) =>
    route.fulfill({ json: { bearer_token: "synthetic-test-token" } }),
  );
  await page.route("http://127.0.0.1:8000/api/v1/conversations", (route) =>
    route.fulfill({ json: { conversation_id: "synthetic-conversation" } }),
  );
  await page.route("**/api/v1/conversations/*/responses", async (route) => {
    await responseGate;
    try {
      await route.fulfill({ json: { content: "This answer should not be shown." } });
    } catch {
      // The browser may already have closed the request after the user cancelled it.
    }
  });

  await page.goto("/");
  await page.getByLabel("Your message").fill("Synthetic cancellation prompt");
  await page.getByRole("button", { name: "Send" }).click();
  const failedRequest = page.waitForEvent("requestfailed", (request) =>
    request.url().includes("/responses"),
  );
  await page.getByRole("button", { name: "Cancel response" }).click();
  await failedRequest;
  await expect(page.locator(".conversation-error")).toContainText("Response cancelled");
  await expect(page.getByLabel("Your message")).toHaveValue("Synthetic cancellation prompt");
  await expect(
    page.getByRole("log").getByText("Synthetic cancellation prompt", { exact: true }),
  ).toHaveCount(0);
  releaseResponse?.();
});

test("synthetic task demo reads and changes only fixed sample records", async ({ page }) => {
  let sampleStatus: "active" | "completed" = "active";
  let sampleRevision = 1;
  await page.route("http://127.0.0.1:8000/api/v1/sessions", (route) =>
    route.fulfill({ json: { bearer_token: "synthetic-task-session" } }),
  );
  await page.route("http://127.0.0.1:8000/api/v1/tasks/demo", (route) =>
    route.fulfill({
      json: {
        mode: "synthetic_demo",
        tasks: [
          {
            task_id: "sample-review-outline",
            title: "Review the sample project outline",
            status: sampleStatus,
            revision: sampleRevision,
          },
        ],
      },
    }),
  );
  await page.route("http://127.0.0.1:8000/api/v1/tasks/demo/*/status", async (route) => {
    const body = route.request().postDataJSON() as {
      status: "active" | "completed";
      expected_revision: number;
    };
    sampleStatus = body.status;
    sampleRevision += 1;
    await route.fulfill({
      json: {
        task_id: "sample-review-outline",
        title: "Review the sample project outline",
        status: sampleStatus,
        revision: sampleRevision,
      },
    });
  });

  await page.goto("/");
  await page.getByRole("button", { name: "Synthetic task demo" }).click();
  await expect(page.getByRole("heading", { name: /a small step, in view/i })).toBeVisible();
  await expect(page.getByRole("note")).toContainText("Synthetic demo only");
  await expect(page.getByText("Review the sample project outline")).toBeVisible();
  await page.getByRole("button", { name: "Mark complete" }).click();
  await expect(page.getByRole("button", { name: "Reopen sample" })).toBeVisible();
  await expect(page.getByText("Sample revision 2")).toBeVisible();
});
