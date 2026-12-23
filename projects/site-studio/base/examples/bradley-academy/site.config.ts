// Where the site lives. Change these lines for your own site, or set the environment variables when
// you build. A project site on GitHub Pages: "/repository-name/". Your own domain: "/".
export const siteBase = process.env.SITE_BASE ?? "/practical-ai/";
export const siteUrl = (process.env.SITE_URL ?? "https://bar181.github.io/practical-ai").replace(/\/$/, "");

// Off until set. SITE_GA_ID is a Google Analytics 4 measurement ID (G-...): the site then asks each
// visitor first and loads analytics only after a yes. SITE_GSC is the Search Console HTML-tag token.
export const analyticsId = process.env.SITE_GA_ID ?? "";
export const searchConsoleToken = process.env.SITE_GSC ?? "";

// WiseGeo, Bradley's company (its own one-page site in ../wisegeo/, deployed separately on Vercel).
export const wisegeoUrl = (process.env.SITE_WISEGEO_URL ?? "https://wisegeo.com").replace(/\/$/, "");

// The site's name and one line about it, for AI agents (160 characters at most).
export const siteName = "Bradley Academy";
export const siteSummary = "Bradley Ross, his research in deterministic AI, and Practical AI: free, open-source tools for everyday work.";

// What AI systems may do with the pages, written to robots.txt and the site's manifest: list them in
// search ("search"), read them to answer someone's question ("ai-input"), and train models on them
// ("ai-train"). All yes: Bradley's decision, 22 December 2026. Choose your own before you copy this.
export const contentSignals: Record<string, "yes" | "no"> = { search: "yes", "ai-input": "yes", "ai-train": "yes" };

// The AI crawlers robots.txt names, by what they do. Every other crawler is allowed too.
export const aiCrawlers = [
  // AI search, and assistants fetching a page someone asked about
  "OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User",
  // Training
  "GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "CCBot", "meta-externalagent", "Amazonbot",
];
