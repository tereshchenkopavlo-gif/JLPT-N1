const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  try {
    const context = await browser.newContext({ offline: true, viewport: {width: 412, height: 900} });
    const page = await context.newPage();
    const requests = [], errors = [];
    page.on("request", request => { if (/^https?:/.test(request.url())) requests.push(request.url()); });
    page.on("pageerror", error => errors.push(error.message));
    await page.goto(pathToFileURL(process.argv[2]).href);
    await page.evaluate(() => {
      for (const word of DEFAULT_VOCAB) state.vp[word.id] = {status: "S"};
      for (const item of GRAMMAR) state.gp[item.id] = {status: "S"};
      state.vp[1510] = {status: "X"};
      state.vp[3005] = {status: "G"};
      state.gp[9] = {status: "G"};
      if (!saveStorage()) throw new Error("file storage unavailable");
      render();
    });
    await page.locator("#btnStartSession").click();
    await page.locator("#sessBody").waitFor({state:"visible"});
    const targets = await page.evaluate(() => curSession.items.map(it => it.kind + ":" + it.id));
    assert.deepEqual(targets.sort(), ["g:9", "v:3005"]);
    const total = await page.evaluate(() => curSession.passages.length);
    let answered = 0;
    for (let i = 0; i < total; i++) {
      const choice = page.locator('.qchoice[data-qi="0"][data-ci="0"]');
      if (await choice.count()) {
        await choice.click();
        await page.locator("#exp-0.show").waitFor({state:"visible"});
        answered++;
      }
      for (const button of await page.locator('.raterow .ratebtn[data-g="S"]').all()) await button.click();
      await page.locator("#btnPassageNext").click();
    }
    await page.locator("#sessDone").waitFor({state:"visible"});
    await page.reload();
    assert.deepEqual(await page.evaluate(() => [state.vp[1510].status,state.vp[3005].status,state.gp[9].status]), ["X","S","S"]);
    assert.ok(answered > 0);
    assert.ok(requests.every(url => new URL(url).origin === "https://fonts.googleapis.com"));
    assert.deepEqual(errors, []);
    console.log(JSON.stringify({pass:true, localFile:true, offline:true, viewport:412, total, answered, targets, networkRequests:requests, pageErrors:errors},null,2));
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
