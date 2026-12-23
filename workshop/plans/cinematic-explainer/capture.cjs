// capture.cjs: makes img/poster.webp and img/journey.webp from example/cosmic-zoom.html.
//
// poster.webp is the stage at the Planck length, the first stop. journey.webp is three stops side by
// side: the Planck length, Earth and the observable universe. social.jpg is the poster at 1200 by 630,
// the picture a link to the featured page shows. The website's featured section uses all three.
// Run from the repository root:  node workshop/plans/cinematic-explainer/capture.cjs
// Needs Playwright with its Chromium, which also encodes the WebP.
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const here = __dirname;
const file = "file://" + path.join(here, "example", "cosmic-zoom.html");

async function webp(b, pngs, width, height, type = "image/webp") {
  const q = await b.newPage();
  const data = await q.evaluate(async ({ list, width, height, type }) => {
    const c = document.createElement("canvas"); c.width = width; c.height = height;
    const g = c.getContext("2d"); const w = width / list.length;
    for (let i = 0; i < list.length; i++) {
      const img = new Image(); img.src = `data:image/png;base64,${list[i]}`; await img.decode();
      const sh = Math.min(img.height, img.width * height / w), sw = sh * w / height;   // a centred crop, never a squash
      g.drawImage(img, (img.width - sw) / 2, (img.height - sh) / 2, sw, sh, i * w, 0, w, height);
    }
    return c.toDataURL(type, 0.82).split(",")[1];
  }, { list: pngs.map((p) => p.toString("base64")), width, height, type });
  await q.close();
  return Buffer.from(data, "base64");
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const shot = async (id) => {
    await p.goto(file + "#" + id); await p.reload(); await p.waitForTimeout(6500);
    return (await p.$("#stage")).screenshot();
  };
  const planck = await shot("planck-length");
  fs.writeFileSync(path.join(here, "img", "poster.webp"), await webp(b, [planck], 1252, 705));
  fs.writeFileSync(path.join(here, "img", "social.jpg"), await webp(b, [planck], 1200, 630, "image/jpeg"));
  const strip = [planck, await shot("earth"), await shot("observable-universe")];
  fs.writeFileSync(path.join(here, "img", "journey.webp"), await webp(b, strip, 1878, 352));
  for (const f of ["poster.webp", "journey.webp", "social.jpg"]) console.log(f, Math.round(fs.statSync(path.join(here, "img", f)).size / 1024), "KB");
  await b.close();
})();
