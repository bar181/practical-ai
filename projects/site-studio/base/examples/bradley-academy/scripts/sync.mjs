// Runs before every build. Copies the pictures, the try-it prompts and the guides out of the
// repository, so the site always shows what the project folders say. Its output is not committed.
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { dirname, join, posix } from "node:path";
import { fileURLToPath } from "node:url";
import { marked } from "marked";

const here = dirname(fileURLToPath(import.meta.url));
const site = join(here, "..");
const repo = join(site, "..", "..", "..", "..", "..");
const projects = [
  "artifact-studio", "agentic-process", "document-to-action-brief", "learnings-database", "rare-find",
  "tone-studio", "web-sections", "meeting-notes-to-actions", "write-in-my-voice", "site-studio",
  "practical-ai-guide", "research-brief", "website-audit", "decision-support",
  "rubric-reviewer", "weekly-status-update", "gist-publisher", "cinematic-explainer",
];

// 1. Pictures: each project's _build/img, and the shared images
const media = join(site, "public", "media");
rmSync(media, { recursive: true, force: true });
// Some projects have no pictures yet; they are skipped.
for (const p of projects) {
  const img = join(repo, "projects", p, "_build", "img");
  if (existsSync(img)) cpSync(img, join(media, p), { recursive: true });
}
cpSync(join(repo, "assets", "images"), join(media, "shared"), { recursive: true });
// The research film, its poster and its captions.
cpSync(join(repo, "assets", "videos"), join(media, "videos"), { recursive: true, filter: (f) => !f.endsWith(".md") });
// The owner's photographs, and their light WebP copies (made by scripts/make_webp.py).
cpSync(join(repo, "projects", "artifact-studio", "_build", "photos"), join(media, "photos"), { recursive: true });
cpSync(join(site, "..", "..", "..", "_build", "photos-webp"), join(media, "photos-webp"), { recursive: true });
// The featured explainer, from its plan: the page itself at /featured/cosmic-zoom.html, and its pictures.
const plan = join(repo, "workshop", "plans", "cinematic-explainer");
mkdirSync(join(site, "public", "featured"), { recursive: true });
cpSync(join(plan, "example", "cosmic-zoom.html"), join(site, "public", "featured", "cosmic-zoom.html"));
cpSync(join(plan, "img"), join(media, "featured"), { recursive: true });

// The width and height of a WebP or SVG picture, read from its first bytes. Other kinds get no size.
function pictureSize(file) {
  const b = readFileSync(file);
  if (file.endsWith(".svg")) {
    const box = b.toString("utf8", 0, 600).match(/viewBox="[\d.]+ [\d.]+ ([\d.]+) ([\d.]+)"/);
    return box ? { width: Math.round(+box[1]), height: Math.round(+box[2]) } : {};
  }
  if (b.toString("latin1", 0, 4) !== "RIFF" || b.toString("latin1", 8, 12) !== "WEBP") return {};
  const kind = b.toString("latin1", 12, 16);
  if (kind === "VP8X") return { width: b.readUIntLE(24, 3) + 1, height: b.readUIntLE(27, 3) + 1 };
  if (kind === "VP8 ") return { width: b.readUInt16LE(26) & 0x3fff, height: b.readUInt16LE(28) & 0x3fff };
  if (kind === "VP8L") { const n = b.readUInt32LE(21); return { width: (n & 0x3fff) + 1, height: ((n >> 14) & 0x3fff) + 1 }; }
  return {};
}

// The size of every project picture, and whether a light video sits beside it (made by
// workshop/tools/make_videos.py). The pages read this, so no picture shifts the page as it loads and an
// animated capture plays as a video that can be paused.
const pictures = {};
for (const p of projects) {
  const dir = join(media, p);
  if (!existsSync(dir)) continue;
  for (const f of readdirSync(dir).sort()) {
    if (!/\.(webp|svg)$/.test(f) || f.endsWith("-poster.webp")) continue;
    const video = f.endsWith(".webp") && existsSync(join(dir, f.replace(/\.webp$/, ".mp4")));
    pictures[`${p}/${f}`] = { ...pictureSize(join(dir, f)), ...(video ? { video: true } : {}) };
  }
}

// 2. Prompts: the first code block under the try-it heading of each README
const headings = {
  "artifact-studio": /^## Try it now/m,
  "agentic-process": /^## Try it now/m,
  "document-to-action-brief": /^## Try it now/m,
  "learnings-database": /^## Get started: try it now/m,
  "rare-find": /^## Play in ChatGPT, or any chatbot/m,
  "tone-studio": /^## Try it now/m,
  "web-sections": /^## Try it now/m,
  "meeting-notes-to-actions": /^## Try it now/m,
  "write-in-my-voice": /^## Try it now/m,
  "site-studio": /^## Get started: try it now/m,
  "practical-ai-guide": /^## Get started: try it now/m,
  "research-brief": /^## Try it now/m,
  "decision-support": /^## Try it now/m,
  "rubric-reviewer": /^## Try it now/m,
  "gist-publisher": /^## Try it now/m,
  "weekly-status-update": /^## Try it now/m,
  "website-audit": /^## Get started: try it now/m,
  "cinematic-explainer": /^## Try it now/m,
  starter: /^## Not sure where to start\?/m,
  featured: /^## Try it now/m,
};
const prompts = {};
for (const [key, heading] of Object.entries(headings)) {
  const file = key === "starter" ? join(repo, "README.md")
    : key === "featured" ? join(repo, "workshop", "plans", "cinematic-explainer", "README.md")
    : join(repo, "projects", key, "README.md");
  const text = readFileSync(file, "utf8");
  const at = text.search(heading);
  if (at < 0) throw new Error(`No try-it heading in ${file}`);
  const block = text.slice(at).match(/```[a-z]*\n([\s\S]*?)\n```/);
  if (!block) throw new Error(`No prompt under the try-it heading in ${file}`);
  prompts[key] = block[1];
}
const out = join(site, "app", "content", "generated");
mkdirSync(out, { recursive: true });
writeFileSync(join(out, "prompts.json"), JSON.stringify(prompts, null, 2));
writeFileSync(join(out, "pictures.json"), JSON.stringify(pictures, null, 2));

// 3. Guides: a project's guides/*.md, read into plain blocks that app/components/Guide.tsx draws.
// A guide is plain Markdown: headings, paragraphs, lists, tables, pictures, links and code blocks.
// A code block with no language is a prompt; sh is a terminal command, json a settings file, text a format.
// One guide per level of use (projects/agentic-process/base/LEVELS.md). The tab is named for who it serves.
const GUIDES = {
  "1-instant.md": { id: "instant", label: "Instant", level: "1" },
  "2-business.md": { id: "business", label: "Business", level: "2" },
  "3-engineers.md": { id: "engineers", label: "Developers", level: "3" },
};
const GITHUB = "https://github.com/bar181/practical-ai";
const unescape = (s) => s.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&");
// The anchor GitHub gives a heading: lower case, punctuation dropped, spaces to hyphens.
const anchor = (s) => s.toLowerCase().replace(/[^a-z0-9 _-]/g, "").trim().replace(/ /g, "-");

// Reads the words of one Markdown line into plain nodes: text, bold, italic, code and links.
function inliner(link, fail) {
  const inline = (tokens = []) => tokens.flatMap((t) => {
    switch (t.type) {
      case "text": return t.tokens ? inline(t.tokens) : [{ t: "text", v: unescape(t.text) }];
      case "escape": return [{ t: "text", v: unescape(t.text) }];
      case "strong": return [{ t: "strong", c: inline(t.tokens) }];
      case "em": return [{ t: "em", c: inline(t.tokens) }];
      case "codespan": return [{ t: "code", v: unescape(t.text) }];
      case "link": return [{ t: "link", href: link(t.href), c: inline(t.tokens) }];
      case "br": return [{ t: "text", v: " " }];
      default: return fail(`"${t.type}" is not supported inside a line: ${t.raw.slice(0, 60)}`);
    }
  });
  return inline;
}
const plainOf = (nodes) => nodes.map((n) => n.v ?? plainOf(n.c)).join("");

function readGuide(slug, file) {
  const { id, label } = GUIDES[file];
  const where = `projects/${slug}/guides/${file}`;
  const fail = (what) => { throw new Error(`${where}: ${what}`); };

  // Where a link in the guide goes on the site: another guide is a tab, the README is the overview,
  // another tool is its page, and any other file opens on GitHub.
  const link = (href) => {
    if (/^[a-z]+:/.test(href)) return href;
    if (href.startsWith("#")) return `#${id}-${href.slice(1)}`;
    const [path, hash = ""] = href.split("#");
    const target = posix.normalize(posix.join("projects", slug, "guides", path));
    const guide = posix.dirname(target) === `projects/${slug}/guides` ? GUIDES[posix.basename(target)] : null;
    if (guide) return hash ? `#${guide.id}-${hash}` : `#${guide.id}`;
    if (target === `projects/${slug}/README.md`) return hash === "try-it-now" ? "#try-it" : "#overview";
    const other = target.match(/^projects\/([a-z0-9-]+)\/README\.md$/);
    if (other && projects.includes(other[1])) return `/tools/${other[1]}`;
    if (!existsSync(join(repo, target))) fail(`the link ${href} points at nothing`);
    return `${GITHUB}/${statSync(join(repo, target)).isDirectory() ? "tree" : "blob"}/main/${target}${hash ? `#${hash}` : ""}`;
  };
  // A picture must be one of the project's own, from _build/img: sync copies those to media/<slug>/.
  const picture = (t) => {
    const target = posix.normalize(posix.join("projects", slug, "guides", t.href));
    const home = `projects/${slug}/_build/img/`;
    if (!target.startsWith(home) || !existsSync(join(repo, target))) fail(`the picture ${t.href} is not in ${home}`);
    // An animated capture with a video of the same name beside it (made by the project's make_videos.py)
    // plays as that video on the site, where it can be paused. GitHub keeps showing the WebP.
    const video = existsSync(join(repo, target.replace(/\.webp$/, ".mp4"))) && target.endsWith(".webp");
    return { src: `${slug}/${target.slice(home.length)}`, alt: unescape(t.text), ...pictureSize(join(repo, target)), ...(video ? { video: true } : {}) };
  };
  const inline = inliner(link, fail);
  const plain = (nodes) => nodes.map((n) => n.v ?? plain(n.c)).join("");

  const doc = { id, label, title: "", lead: null, blocks: [] };
  for (const t of marked.lexer(readFileSync(join(repo, where), "utf8"))) {
    if (t.type === "space") continue;
    // A rule ends the guide: below it are links between the guides on GitHub, which the site's tabs replace.
    if (t.type === "hr") break;
    if (t.type === "heading" && t.depth === 1) doc.title = plain(inline(t.tokens));
    else if (t.type === "heading" && t.depth <= 3) doc.blocks.push({ t: "h", level: t.depth, id: `${id}-${anchor(plain(inline(t.tokens)))}`, c: inline(t.tokens) });
    else if (t.type === "blockquote" && !doc.lead && !doc.blocks.length) doc.lead = inline(t.tokens[0].tokens);
    else if (t.type === "paragraph") {
      const words = t.tokens.filter((x) => !(x.type === "text" && !x.text.trim()));
      if (words.length && words.every((x) => x.type === "image")) doc.blocks.push({ t: "pics", pics: words.map(picture) });
      else doc.blocks.push({ t: "p", c: inline(t.tokens) });
    }
    else if (t.type === "list") doc.blocks.push({ t: t.ordered ? "ol" : "ul", items: t.items.map((item) => inline(item.tokens)) });
    else if (t.type === "code") doc.blocks.push({ t: "code", lang: t.lang || "", v: t.text });
    else if (t.type === "table") doc.blocks.push({ t: "table", head: t.header.map((c) => inline(c.tokens)), rows: t.rows.map((r) => r.map((c) => inline(c.tokens))) });
    else fail(`"${t.type}" is not supported in a guide: ${t.raw.slice(0, 60)}`);
  }
  if (!doc.title) fail("a guide starts with a # title");
  return doc;
}
const guides = {};
for (const p of projects) {
  const folder = join(repo, "projects", p, "guides");
  guides[p] = existsSync(folder) ? Object.keys(GUIDES).filter((f) => existsSync(join(folder, f))).map((f) => readGuide(p, f)) : [];
}
writeFileSync(join(out, "guides.json"), JSON.stringify(guides, null, 2));

// 4. Questions: the "## Questions" section of each README, one "### question" at a time. The tool
// page shows them and gives them to search engines and AI assistants as structured data, so the
// answers on the site are always the README's own.
function readQuestions(slug) {
  const where = slug ? `projects/${slug}/README.md` : "README.md";
  const fail = (what) => { throw new Error(`${where}: ${what}`); };
  const home = slug ? `projects/${slug}` : ".";
  const link = (href) => {
    if (/^[a-z]+:/.test(href)) return href;
    if (href.startsWith("#")) return /try-it-now|play-in-chatgpt|not-sure-where-to-start/.test(href) ? (slug ? "#try-it" : "#start") : `${GITHUB}/tree/main/${home}${href}`;
    const [path, hash = ""] = href.split("#");
    const target = posix.normalize(posix.join(home, path)).replace(/\/$/, "");
    if (target === "llms.txt") return "/llms.txt";
    const guide = slug && posix.dirname(target) === `projects/${slug}/guides` ? GUIDES[posix.basename(target)] : null;
    if (guide) return `#${guide.id}`;
    const other = target.match(/^projects\/([a-z0-9-]+)(\/README\.md)?$/);
    if (other && projects.includes(other[1])) return other[1] === slug ? "#overview" : `/tools/${other[1]}`;
    if (!existsSync(join(repo, target))) fail(`the link ${href} points at nothing`);
    return `${GITHUB}/${statSync(join(repo, target)).isDirectory() ? "tree" : "blob"}/main/${target}${hash ? `#${hash}` : ""}`;
  };
  const inline = inliner(link, fail);
  const text = readFileSync(join(repo, where), "utf8");
  const at = text.search(/^## Questions\s*$/m);
  if (at < 0) return [];
  const items = [];
  for (const t of marked.lexer(text.slice(at).replace(/^## Questions\s*\n/, "").split(/^## /m)[0])) {
    if (t.type === "space") continue;
    if (t.type === "heading" && t.depth === 3) { items.push({ q: plainOf(inline(t.tokens)), a: [] }); continue; }
    const item = items.at(-1);
    if (!item) fail("the Questions section starts with a ### question");
    if (t.type === "paragraph") item.a.push({ t: "p", c: inline(t.tokens) });
    else if (t.type === "list") item.a.push({ t: t.ordered ? "ol" : "ul", items: t.items.map((x) => inline(x.tokens)) });
    else if (t.type === "code") item.a.push({ t: "code", lang: t.lang || "", v: t.text });
    else fail(`"${t.type}" is not supported in an answer: ${t.raw.slice(0, 60)}`);
  }
  // A tool's direct answer, "What is it?", is the README's paragraph near the top that starts with the
  // tool's name and "is". The README states it once; the page and structured data lead with it.
  if (slug) {
    const name = text.match(/^<h1[^>]*>([^<]+)<\/h1>|^# (.+)$/m);
    const title = (name?.[1] ?? name?.[2] ?? "").trim();
    const top = text.slice(0, at);
    const para = top.split(/\n\s*\n/).map((x) => x.trim()).find((x) => new RegExp(`^(The )?${title.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")} is `, "i").test(x));
    if (!para) fail(`no paragraph near the top starts "${title} is": the direct answer, 40 to 60 words`);
    const words = para.split(/\s+/).length;
    if (words < 35 || words > 65) fail(`the direct answer is ${words} words; keep it to 40 to 60`);
    items.unshift({ q: `What is ${/^The /.test(para) ? "the " : ""}${title}?`, a: [{ t: "p", c: inline(marked.lexer(para)[0].tokens) }] });
  }
  // The plain words of each answer, for structured data
  for (const item of items) item.text = item.a.map((b) => (b.t === "p" ? plainOf(b.c) : b.t === "code" ? b.v : b.items.map(plainOf).join("; "))).join(" ");
  return items;
}
// 5. Levels: the three ways to use a tool, from its _build/site.json. The tool page's cards, its Level 1
// demonstration and its tab names follow this file, so they never drift from the project folder.
function readLevels(slug) {
  const file = join(repo, "projects", slug, "_build", "site.json");
  if (!existsSync(file)) return null;
  const card = JSON.parse(readFileSync(file, "utf8"));
  const fail = (what) => { throw new Error(`projects/${slug}/_build/site.json: ${what}`); };
  const ids = Object.fromEntries(Object.entries(GUIDES).map(([f, g]) => [`guides/${f}`, g.id]));
  const picture = (src) => {
    if (!src) return undefined;
    if (!src.startsWith("_build/img/") || !existsSync(join(repo, "projects", slug, src))) fail(`the picture ${src} is not in _build/img/`);
    return `${slug}/${src.slice("_build/img/".length)}`;
  };
  const levels = ["1", "2", "3"].map((n) => {
    const lv = card.levels?.[n];
    if (!lv) fail(`level ${n} is missing`);
    if (lv.applies === false) return { n, applies: false, reason: lv.reason };
    const shot = (d, side) => ({ name: side === "before" ? "Before" : "After", src: picture(d[side]?.src), alt: d[side]?.alt ?? fail(`the ${side} picture of ${d.name} has no alt`) });
    const demos = (lv.demos ?? []).map((d) => ({ name: d.name, before: shot(d, "before"), after: shot(d, "after"), href: d.href, caption: d.caption }));
    return {
      n, applies: true, title: lv.title, headline: lv.headline, line: lv.line, audience: lv.audience,
      configuration: lv.configuration, cta: lv.cta, how: lv.how, tab: ids[lv.guide] ?? null, demos, demoPage: lv.demo_page,
      evidence: { status: lv.evidence?.status, text: lv.evidence?.text },
    };
  });
  return { name: card.name, levels };
}
const levelsByTool = {};
for (const p of projects) { const l = readLevels(p); if (l) levelsByTool[p] = l; }
writeFileSync(join(out, "levels.json"), JSON.stringify(levelsByTool, null, 2));

const questions = { "practical-ai": readQuestions(null) };
for (const p of projects) questions[p] = readQuestions(p);
writeFileSync(join(out, "questions.json"), JSON.stringify(questions, null, 2));
const withGuides = Object.values(guides).filter((g) => g.length).length;
console.log(`sync: pictures for ${projects.length} projects, ${Object.keys(prompts).length} prompts, guides for ${withGuides}, questions for ${Object.values(questions).filter((q) => q.length).length}, levels for ${Object.keys(levelsByTool).length}`);
