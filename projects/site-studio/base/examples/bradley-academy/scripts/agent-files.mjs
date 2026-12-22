// Writes the files AI agents look for, from the pages just built, so they never drift from the site:
//   /index.md, /research.md, /tools/<slug>.md   each page's words as Markdown
//   /skills/<name>/SKILL.md                     the tools' skills, copied from the project folders
//   /.well-known/arw.json                       the site, its pages and its skills (ARW 1.0)
//   /.well-known/agent-skills/index.json        the skills, each with a checksum (Agent Skills Discovery 0.2.0)
//   /.well-known/ai-catalog.json                the skills again, for AI Catalog readers (AI Catalog 0.9)
// This is a site to read. It has no API, MCP server, login or payments, so none is declared here: add
// one only when it exists. A .well-known file works only at the root of a domain.
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import TurndownService from "turndown";
import { tables } from "turndown-plugin-gfm";
import { contentSignals, siteName, siteSummary, siteUrl } from "../site.config.ts";
import { markdownPath } from "../app/lib/markdown-path.ts";

const unescape = (s) => s.replace(/&quot;/g, '"').replace(/&#x27;|&#39;/g, "'").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
const sha256 = (file) => `sha256:${createHash("sha256").update(readFileSync(file)).digest("hex")}`;
const json = (file, data) => { mkdirSync(dirname(file), { recursive: true }); writeFileSync(file, `${JSON.stringify(data, null, 2)}\n`); };

function converter(pageUrl) {
  const td = new TurndownService({ headingStyle: "atx", codeBlockStyle: "fenced", bulletListMarker: "-" });
  td.use(tables);
  // Controls and drawings say nothing in Markdown.
  td.remove(["button", "svg", "script", "style", "iframe", "video"]);
  td.addRule("hidden", { filter: (n) => n.getAttribute?.("aria-hidden") === "true", replacement: () => "" });
  td.addRule("picture", {
    filter: "img",
    replacement: (_, n) => (n.getAttribute("alt") ? `![${n.getAttribute("alt")}](${new URL(n.getAttribute("src"), pageUrl)})` : ""),
  });
  // A card is one link around a heading and a picture: keep its words, on one line.
  td.addRule("link", {
    filter: (n) => n.nodeName === "A" && n.getAttribute("href"),
    replacement: (content, n) => {
      const words = content.replace(/!\[[^\]]*\]\([^)]*\)/g, "").replace(/^\s*#+\s*/gm, "").replace(/\s+/g, " ").trim();
      return words ? `[${words}](${new URL(n.getAttribute("href"), pageUrl)})` : "";
    },
  });
  return td;
}

// What people ask for when they need the skill: the phrases its description quotes, five at most. Two
// descriptions quote none, so theirs are here, in the description's own words.
const ASKS = {
  "agentic-process": ["turn this idea into a tool", "build a tool from this plan", "package this spec as a tool"],
  "rare-find": ["play Rare Find", "play today's Rare Find", "play a trivia game where rare answers win"],
};
const asksFor = (name, description) => {
  const quoted = [...description.matchAll(/"([^"]+)"/g)].map((m) => m[1]).slice(0, 5);
  const asks = quoted.length ? quoted : ASKS[name];
  if (!asks) throw new Error(`${name}: quote what people ask for in the skill's description, or add it to ASKS`);
  return asks;
};

/** The SKILL.md of every project that has one, and its folder when the skill needs other files. */
function findSkills(repo) {
  // A copy of this site on its own has no project folders around it, and so no skills.
  if (!existsSync(join(repo, "projects", "site-studio"))) return [];
  return readdirSync(join(repo, "projects")).sort().flatMap((project) => {
    const folder = join(repo, "projects", project, "skills", project);
    const file = [join(folder, "SKILL.md"), join(repo, "projects", project, "base", "SKILL.md")].find((f) => existsSync(f));
    if (!file) return [];
    const head = readFileSync(file, "utf8").match(/^---\n([\s\S]*?)\n---/)?.[1] ?? "";
    const field = (key) => head.match(new RegExp(`^${key}: (.+)$`, "m"))?.[1].trim().replace(/^"(.*)"$/, "$1");
    const name = field("name"), description = field("description");
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(name ?? "") || !description || description.length < 20 || description.length > 1024)
      throw new Error(`${file}: a skill needs a name, and a description on one line of 1024 characters at most`);
    const extras = ["references", "assets", "scripts"].filter((d) => existsSync(join(dirname(file), d)));
    return [{ name, description, file, extras }];
  });
}

export function writeAgentFiles({ client, repo, paths }) {
  const wellKnown = join(client, ".well-known");

  // 1. Each page as Markdown, from the HTML a visitor gets
  const content = paths.map((path) => {
    const html = readFileSync(join(client, path, "index.html"), "utf8");
    const pick = (re, what) => unescape(html.match(re)?.[1] ?? (() => { throw new Error(`${path}: no ${what}`); })());
    const title = pick(/<title>([^<]+)<\/title>/, "title");
    const description = pick(/<meta name="description" content="([^"]+)"/, "description");
    const url = `${siteUrl}${path}`;
    // The page's styles set neighbouring elements apart; in plain words they need a space between them.
    const main = html.slice(html.indexOf("<main"), html.indexOf("</main>") + 7).replace(/(<\/(?:a|strong|em|span|h\d|p)>)(<(?:a|strong|em|span|h\d|p)\b)/g, "$1 $2");
    const body = converter(url).turndown(main);
    const file = join(client, markdownPath(path));
    mkdirSync(dirname(file), { recursive: true });
    writeFileSync(file, `---\ntitle: ${JSON.stringify(title)}\ndescription: ${JSON.stringify(description)}\nurl: ${url}\n---\n\n${body}\n`);
    return { url, canonical: url, description, og_title: title, markdown_url: `${siteUrl}${markdownPath(path)}`, authored: false };
  });

  // 2. The skills, at one address each. A skill with files of its own is also one archive.
  const skills = findSkills(repo).map((s) => {
    const folder = join(client, "skills", s.name);
    mkdirSync(folder, { recursive: true });
    copyFileSync(s.file, join(folder, "SKILL.md"));
    const doc = { url: `${siteUrl}/skills/${s.name}/SKILL.md`, digest: sha256(join(folder, "SKILL.md")) };
    if (!s.extras.length) return { ...s, doc, type: "skill-md", ...doc, media: "application/agent-skills+md" };
    const archive = join(client, "skills", `${s.name}.tar.gz`);
    execFileSync("tar", ["-czf", archive, "-C", dirname(s.file), "SKILL.md", ...s.extras]);
    return { ...s, doc, type: "archive", url: `${siteUrl}/skills/${s.name}.tar.gz`, digest: sha256(archive), media: "application/agent-skills+gzip" };
  });
  if (skills.length) json(join(wellKnown, "agent-skills", "index.json"), {
    $schema: "https://schemas.agentskills.io/discovery/0.2.0/schema.json",
    skills: skills.map(({ name, type, description, url, digest }) => ({ name, type, description, url, digest })),
  });

  // 3. The manifest. Profile ARW-1: pages to read. "authored: false" because the Markdown is made from
  // the page, not written by hand.
  json(join(wellKnown, "arw.json"), {
    version: "1.0",
    profile: "ARW-1",
    site: { name: siteName, description: siteSummary, homepage: `${siteUrl}/` },
    content_signals: Object.fromEntries(Object.entries(contentSignals).map(([k, v]) => [k.replaceAll("-", "_"), v])),
    content,
    ...(skills.length ? { skills: skills.map(({ name, description, doc }) => ({ name, description, skill_doc: doc.url, digest: doc.digest, tools_required: [] })) } : {}),
  });

  // 4. The catalog
  const host = new URL(siteUrl).host;
  json(join(wellKnown, "ai-catalog.json"), {
    specVersion: "0.9",
    host: { displayName: siteName, documentationUrl: `${siteUrl}/llms.txt` },
    entries: [
      ...skills.map((s) => ({ identifier: `urn:air:${host}:${s.name}:skill`, displayName: s.name, type: s.media, description: s.description, representativeQueries: asksFor(s.name, s.description), url: s.url })),
    ],
  });
  return { pages: content.length, skills: skills.length };
}
