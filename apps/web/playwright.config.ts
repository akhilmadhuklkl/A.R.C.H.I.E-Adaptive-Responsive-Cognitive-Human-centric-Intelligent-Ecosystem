import { defineConfig, devices } from "@playwright/test";

const desktop = { viewport: { width: 1440, height: 960 } };
const mobile = { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true };

export default defineConfig({
  testDir: "./e2e",
  fullyParallel: true,
  reporter: "list",
  use: {
    baseURL: "http://127.0.0.1:3100",
    trace: "retain-on-failure",
  },
  projects: [
    { name: "chromium-desktop", use: { ...devices["Desktop Chrome"], ...desktop } },
    {
      name: "chromium-mobile",
      use: { ...devices["Desktop Chrome"], ...mobile },
    },
    {
      name: "chrome-desktop",
      use: { ...devices["Desktop Chrome"], ...desktop, channel: "chrome" },
    },
    {
      name: "chrome-mobile",
      use: { ...devices["Desktop Chrome"], ...mobile, channel: "chrome" },
    },
  ],
  webServer: {
    command:
      '"C:/Users/User/AppData/Roaming/fnm/node-versions/v26.15.1/installation/node.exe" node_modules/next/dist/bin/next dev --hostname 127.0.0.1 --port 3100',
    url: "http://127.0.0.1:3100",
    reuseExistingServer: !process.env.CI,
    timeout: 120_000,
  },
});
