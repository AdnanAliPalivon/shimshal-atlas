import { expect, test } from "@playwright/test";

test("first visit: welcome, then home with real counts", async ({ page }) => {
  await page.goto("./");
  await expect(page.getByRole("heading", { name: "A valley, recorded with care." })).toBeVisible();
  await page.getByRole("button", { name: "Next" }).click();
  await page.getByRole("button", { name: "Next" }).click();
  await page.getByRole("button", { name: "Begin" }).click();
  await expect(page.getByText(/Search \d+ entries/)).toBeVisible();
  await expect(page.getByRole("navigation", { name: "Main" })).toBeVisible();
});

test.describe("returning visitor", () => {
  test.beforeEach(async ({ page }) => {
    await page.addInitScript(() => localStorage.setItem("shimshal-atlas:v1", JSON.stringify({ v: 1, welcomed: true })));
  });

  for (const reducedMotion of ["no-preference", "reduce"] as const) {
    test(`micro-animations play (${reducedMotion} motion)`, async ({ page }) => {
      await page.emulateMedia({ reducedMotion });
      await page.goto("./#/e/SA-MAM-0005");
      const invite = page.getByRole("button", { name: "I've seen signs of one" });
      const anim = (sel: string) => page.locator(sel).first().evaluate((el) => getComputedStyle(el).animationName);
      expect(await invite.evaluate((el) => getComputedStyle(el).animationName)).toBe("pulse");
      expect(await anim(".sheen")).toBe("sheen");
      expect(await anim(".tdot.fill")).toBe("dotfill");
      await invite.click();
      await expect(page.getByText("Lucky you!")).toBeVisible();
      await expect(page.getByText("No. 1")).toBeVisible();
      expect(await page.getByText("No. 1").evaluate((el) => getComputedStyle(el.parentElement!).animationName)).toBe("stamp");
      expect(await page.locator('[aria-live="polite"] span[aria-hidden="true"] span').count()).toBeGreaterThan(0); // confetti
      expect(await anim(".tabbar a[aria-current='page'] svg")).toBe("bob");
    });
  }

  test("search by Wakhi name finds both choughs", async ({ page }) => {
    await page.goto("./#/search");
    await page.getByLabel("Search the atlas").fill("qarga");
    await expect(page.getByText("2 matches")).toBeVisible();
    await expect(page.getByRole("link", { name: /Alpine Chough/ })).toBeVisible();
    await expect(page.getByRole("link", { name: /Red-billed Chough/ })).toBeVisible();
  });

  test("snow leopard: evidence, privacy, sources and a met stamp", async ({ page }) => {
    await page.goto("./#/e/SA-MAM-0001");
    await expect(page.getByRole("heading", { name: "Snow leopard", level: 1 })).toBeVisible();
    await page.getByRole("button", { name: /Confirmed/ }).click();
    await expect(page.getByText("How sure are we? Very.")).toBeVisible();
    await expect(page.getByText("Why we don't show where")).toBeVisible();
    await page.getByRole("button", { name: /Sources & credits/ }).click();
    await expect(page.getByText("Sources", { exact: true })).toBeVisible();
    await page.getByRole("button", { name: "I've seen signs of one" }).click();
    await expect(page.getByText("No. 1")).toBeVisible();
    await expect(page.getByText("Lucky you!")).toBeVisible();
    await page.goto("./#/finds");
    await expect(page.getByRole("link", { name: "Snow leopard" })).toBeVisible();
  });

  test("bird pages play a song; finds can save sounds offline", async ({ page }) => {
    await page.goto("./#/e/SA-BRD-0001");
    await expect(page.getByRole("button", { name: /Play: Black Redstart/ })).toBeVisible();
    await page.goto("./#/finds");
    await expect(page.getByRole("button", { name: "Save all sounds for offline" })).toBeVisible();
  });

  test("climbing the valley dims animals out of range", async ({ page }) => {
    await page.goto("./#/g/mammals");
    await page.getByLabel("Height in metres").fill("5800");
    await expect(page.getByText(/can live at this height|lives up here/)).toBeVisible();
  });

  test("satellite map pins open a place; the valley list groups cards", async ({ page }) => {
    await page.route("https://tiles.maps.eox.at/**", (r) => r.fulfill({ status: 204 })); // no network needed
    await page.goto("./#/map");
    await page.getByRole("button", { name: "Distaghil Sar", exact: true }).dispatchEvent("click"); // pins can overlap before zooming in
    await expect(page.getByRole("link", { name: "Open Distaghil Sar" })).toBeVisible();
    await page.getByRole("radio", { name: "Altitude" }).click();
    await page.getByRole("button", { name: /Layers/ }).click();
    await page.getByRole("switch", { name: /Peaks/ }).click();
    await expect(page.locator('[title="Distaghil Sar"]')).toHaveCount(0);
    await page.goto("./#/zone/all");
    await expect(page.getByRole("heading", { name: "Everything recorded here" })).toBeVisible();
    await page.getByRole("button", { name: /Show all \d+ Plants/ }).click();
    await expect(page.getByRole("button", { name: /Show all \d+ Plants/ })).toHaveCount(0);
    await page.goto("./#/learn");
    await expect(page.getByRole("heading", { name: "Wakhi words" })).toBeVisible();
    await page.getByRole("link", { name: /How the Mountains Were Made/ }).click();
    await expect(page.getByRole("heading", { name: "Did you know?" })).toBeVisible();
    await page.getByText("Read the full version").click();
    await expect(page.getByText(/Searle & Hacker/).first()).toBeVisible();
  });

  test("short stories: glacier slider, gold or pyrite, trust mark", async ({ page }) => {
    await page.goto("./#/learn");
    await page.getByRole("link", { name: /Why glaciers surge/ }).click();
    await expect(page.getByRole("heading", { name: "Khurdopin Glacier", level: 1 })).toBeVisible();
    await expect(page.getByLabel("Slide between 2015 and 2017")).toBeAttached();
    await expect(page.getByRole("heading", { name: "Surge after surge" })).toBeVisible();
    await page.getByRole("button", { name: "1979", exact: true }).click();
    await expect(page.getByText(/Ice raced over 5 km in a year/)).toBeVisible();
    await expect(page.getByText("A hundred years ago")).toBeVisible();
    await expect(page.getByText(/From the valley · local knowledge/)).toBeVisible();
    await page.goto("./#/learn/gold");
    await expect(page.getByRole("heading", { name: "Scratch test" })).toBeVisible();
    await page.goto("./#/learn/trust");
    await expect(page.getByText("People here know it.")).toBeVisible();
    await page.goto("./#/");
    await page.getByRole("link", { name: /Glaciers & water/ }).click();
    await expect(page.getByRole("heading", { name: "Glaciers & water", level: 1 })).toBeVisible();
    await expect(page.getByRole("heading", { name: "Peaks" })).toHaveCount(0);
  });

  test("daily guess gives kind feedback and moves on", async ({ page }) => {
    await page.goto("./#/quiz");
    await expect(page.getByRole("heading", { name: "Who is this?" })).toBeVisible();
    const options = page.locator("button[aria-disabled]");
    await expect(options).toHaveCount(3);
    for (let i = 0; i < 3; i++) {
      await options.nth(i).click();
      if (await page.getByRole("button", { name: /Next photo/ }).isVisible()) break;
      await expect(page.getByText("Not this one.")).toBeVisible();
    }
    await expect(page.getByRole("button", { name: "Next photo" })).toBeVisible();
    await expect(page.getByText(/^(First try|You got there)$/)).toBeVisible();
    // the answer, its buttons and the photo all fit on one phone screen
    expect(await page.evaluate(() => document.scrollingElement!.scrollHeight <= innerHeight + 1)).toBe(true);
  });

  test("works offline after the first visit", async ({ page, context, browserName }) => {
    test.skip(browserName === "webkit", "Playwright's WebKit does not run service workers");
    await page.goto("./");
    await page.evaluate(async () => { await navigator.serviceWorker.ready; });
    await page.reload();
    await context.setOffline(true);
    await page.goto("./#/e/SA-GLA-0001");
    await expect(page.getByRole("heading", { name: "Khurdopin Glacier", level: 1 })).toBeVisible();
    await context.setOffline(false);
  });
});

test("installable: manifest and icons", async ({ request }) => {
  const m = await (await request.get("./manifest.webmanifest")).json();
  expect(m.display).toBe("standalone");
  for (const i of m.icons) expect((await request.get("./" + i.src)).ok()).toBe(true);
  expect((await request.get("./apple-touch-icon.png")).ok()).toBe(true);
});
