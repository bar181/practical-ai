// capture.cjs: makes img/result.webp, the first screen of a real reply, for the website and the card,
// and img/before.webp, the same window showing the message that was sent: the reviews as pasted.
//
// It renders the unedited reply from the worked example's run
// (quality-results/runs/2026-12-01-instant-plant-shop/round-5/reply.md) in a plain chat window, the
// same frame the other tools' result.webp captures use, and captures the first screen.
// Run from the repository root:  node projects/feedback-themes/_build/capture.cjs
// Needs Playwright with its Chromium, which also encodes the WebP, and marked from the site's
// node_modules: run npm install in projects/site-studio/base/examples/bradley-academy first.
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const here = __dirname;
const repo = path.join(here, "..", "..", "..");
const reply = fs.readFileSync(path.join(here, "..", "quality-results", "runs", "2026-12-01-instant-plant-shop", "round-5", "reply.md"), "utf8");

const css = `body{margin:0;background:#fff;font:17px/1.6 "Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1d2430}
.win{border:1px solid #e3e6ea;border-radius:18px;overflow:hidden;margin:0}
.bar{display:flex;align-items:center;gap:8px;padding:14px 18px;background:#f6f7f8;border-bottom:1px solid #e6e8eb;color:#5b6470;font-size:15px}
.dot{width:12px;height:12px;border-radius:50%;background:#d5d8dc}.bar span{margin-left:12px}
.chat{padding:22px 26px}
.me{margin:0 0 26px auto;max-width:80%;background:#eef1f4;border-radius:16px;padding:14px 18px;color:#3b4350}
.ai{display:flex;gap:14px}.av{flex:none;width:30px;height:30px;border-radius:50%;background:#2d3540;color:#fff;font:700 12px/30px system-ui;text-align:center}
.reply{min-width:0}.reply h1{font-size:19px;margin:16px 0 6px}.reply h2{font-size:17px;margin:14px 0 6px}.reply p{margin:0 0 10px}
.reply hr{border:0;border-top:1px solid #e3e6ea;margin:12px 0}
table{border-collapse:collapse;font-size:13.5px;width:100%}code{font-size:11px;color:#b8473a;letter-spacing:-1px}th,td{border-bottom:1px solid #e3e6ea;padding:6px 8px;text-align:left;vertical-align:top}th{border-bottom:2px solid #9aa3ad}`;
const page = (marked) => `<!doctype html><meta charset="utf-8"><style>${css}</style><div class="win"><div class="bar"><i class="dot"></i><i class="dot"></i><i class="dot"></i><span>A chat with the tool · invented example</span></div>
<div class="chat"><div class="me">Find the themes in this feedback with Feedback themes. [the try-it prompt, and 26 invented plant shop reviews, pasted]</div>
<div class="ai"><div class="av">AI</div><div class="reply">${marked.parse(reply)}</div></div></div></div>`;

(async () => {
  const lib = path.join(repo, "projects/site-studio/base/examples/bradley-academy/node_modules/marked/lib/marked.esm.js");
  const { marked } = await import(require("url").pathToFileURL(lib).href);
  const message = fs.readFileSync(path.join(here, "..", "quality-results", "runs", "2026-12-01-instant-plant-shop", "round-5", "message.txt"), "utf8");
  const esc = (t) => t.replace(/&/g, "&amp;").replace(/</g, "&lt;");
  const before = `<!doctype html><meta charset="utf-8"><style>${css} .me pre{white-space:pre-wrap;font:14px/1.5 "Inter",system-ui,sans-serif;margin:0}</style><div class="win"><div class="bar"><i class="dot"></i><i class="dot"></i><i class="dot"></i><span>A chat with the tool · invented example</span></div>
<div class="chat"><div class="me" style="max-width:92%"><pre>${esc(message)}</pre></div></div></div>`;
  const b = await chromium.launch();
  const q = await b.newPage();
  for (const [name, html] of [["result.webp", page(marked)], ["before.webp", before]]) {
    const p = await b.newPage({ viewport: { width: 760, height: 978 }, deviceScaleFactor: 2 });
    await p.setContent(html);
    const png = await p.screenshot({ clip: { x: 0, y: 0, width: 760, height: 978 } });
    // The browser encodes the WebP, so the capture needs nothing beyond Playwright.
    const webp = await q.evaluate(async (b64) => {
      const img = new Image(); img.src = `data:image/png;base64,${b64}`; await img.decode();
      const c = document.createElement("canvas"); c.width = img.width; c.height = img.height;
      c.getContext("2d").drawImage(img, 0, 0);
      return c.toDataURL("image/webp", 0.82).split(",")[1];
    }, png.toString("base64"));
    const out = path.join(here, "img", name);
    fs.writeFileSync(out, Buffer.from(webp, "base64"));
    console.log("wrote", out, Math.round(fs.statSync(out).size / 1024), "KB");
  }
  await b.close();
})();
