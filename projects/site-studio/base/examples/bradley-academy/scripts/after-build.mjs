// Runs after the build: a 404 page for GitHub Pages, a sitemap, robots.txt and the files for AI agents.
import { copyFileSync, cpSync, existsSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { toolSlugs } from "../app/content/slugs.ts";
import { aiCrawlers, contentSignals, siteBase, siteUrl } from "../site.config.ts";
import { writeAgentFiles } from "./agent-files.mjs";

const client = join(dirname(fileURLToPath(import.meta.url)), "..", "build", "client");
// With a base path such as "/practical-ai/", React Router writes the pre-rendered pages into a folder of
// that name and the app shell into index.html. The published folder is already served at the base path,
// so move the pages up, and keep the shell as 404.html: GitHub Pages serves it for any unknown address,
// and the app then shows its not-found page.
const base = siteBase.replace(/^\/|\/$/g, "");
const nested = base ? join(client, base) : "";
if (nested && existsSync(nested)) {
  copyFileSync(join(client, "index.html"), join(client, "404.html"));
  cpSync(nested, client, { recursive: true });
  rmSync(nested, { recursive: true });
} else if (existsSync(join(client, "__spa-fallback.html"))) {
  copyFileSync(join(client, "__spa-fallback.html"), join(client, "404.html"));
}

const paths = ["/", "/research/", "/tools/", "/about/", "/privacy/", "/featured/cosmic-zoom/", ...toolSlugs.map((s) => `/tools/${s}/`)];
writeFileSync(
  join(client, "sitemap.xml"),
  `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${paths
    .map((p) => `  <url><loc>${siteUrl}${p}</loc></url>`)
    .join("\n")}\n</urlset>\n`,
);
const repo = join(client, "..", "..", "..", "..", "..", "..", "..");
// In the repository, workshop/tools/build_site.py adds the published pages and their own sitemap.
const inRepo = existsSync(join(repo, "workshop", "tools", "build_site.py"));
// A crawler obeys only the group that names it, so both groups carry the whole policy.
const policy = `Content-Signal: ${Object.entries(contentSignals).map(([k, v]) => `${k}=${v}`).join(", ")}\nAllow: /\n`;
writeFileSync(join(client, "robots.txt"), `# Every crawler may read this site.
User-agent: *
${policy}
# AI crawlers and assistants are welcome: search, answers and training.
${aiCrawlers.map((bot) => `User-agent: ${bot}\n`).join("")}${policy}
Sitemap: ${siteUrl}/sitemap.xml
${inRepo ? `Sitemap: ${siteUrl}/sitemap-examples.xml\n` : ""}`);
const agent = writeAgentFiles({ client, repo, paths });
console.log(`after-build: 404.html, sitemap.xml with ${paths.length} pages, robots.txt, ${agent.pages} pages as Markdown, ${agent.skills} skills, .well-known`);
