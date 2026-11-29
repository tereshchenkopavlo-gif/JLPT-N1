const assert = require("node:assert/strict");
const fs = require("node:fs");
const { chromium } = require("playwright");

(async () => {
  const review = JSON.parse(fs.readFileSync("review.json", "utf8"));
  const ids = [...new Set(review.fields.map(row => row.id))];
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  try {
    const page = await browser.newPage();
    const errors = [];
    page.on("pageerror", error => errors.push(error.message));
    let html;
    await page.route("http://n1.test/", route => route.fulfill({contentType: "text/html", body: html}));
    async function load(path) {
      html = fs.readFileSync(path);
      await page.goto("http://n1.test/");
      return page.evaluate(ids => ids.map(id => {
        const word = DEFAULT_VOCAB.find(row => row.id === id);
        const item = {kind: "v", id: String(id), word};
        const def = SmartEngine.getDefinition(word.w, item.kind, item.id);
        const random = Math.random;
        Math.random = () => 0.375;
        try {
          return {
            meaning: def.examples.map(ex => quizMeaningOptions(item, def, ex)),
            reading: quizReadingOptions(item),
            cloze: clozeWordCandidates(item)
          };
        } finally { Math.random = random; }
      }), ids);
    }
    const before = await load("base.html");
    assert.deepEqual(await load("revised.html"), before);
    for (const id of ids) {
      await page.evaluate(async id => {
        showView("cards");
        await openCardDetail("v", String(id));
      }, id);
      const rendered = (await page.locator("#cardDetailBody").innerText()).replace(/\s+/g, " ");
      for (const field of review.fields.filter(row => row.id === id)) {
        assert.ok(rendered.includes(field.field === "usage" ? field.after.replace(/^Іменник, /, "") : field.after), "Missing translation on card " + id + " " + field.field + ": " + field.after + "\n" + rendered);
      }
    }
    assert.deepEqual(errors, []);
    console.log(JSON.stringify({ pass: true, cards: ids, displayedFields: review.fields.length,
      unchangedPools: ["meaning", "reading", "cloze"], candidateSha256: review.sha256, errors }, null, 2));
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
