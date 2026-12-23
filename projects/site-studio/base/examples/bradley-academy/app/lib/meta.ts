import { site } from "../content/site";
import type { Tool } from "../content/types";
import { markdownPath } from "./markdown-path";

/** Structured data (schema.org) about Bradley, for search engines and AI assistants. Facts from About. */
export const personJsonLd = {
  "script:ld+json": {
    "@context": "https://schema.org",
    "@type": "Person",
    name: "Bradley Ross",
    jobTitle: "Senior Agentic Engineer and Research Lead",
    url: `${site.url}/`,
    image: `${site.url}/media/shared/bradley-ross.jpg`,
    sameAs: [site.linkedin, "https://github.com/bar181"],
    worksFor: { "@type": "Organization", name: "WiseGeo Inc." },
    alumniOf: { "@type": "CollegeOrUniversity", name: "Harvard University" },
    knowsAbout: ["Agentic AI", "Deterministic AI", "AISP", "Agentic Common Language (ACL)", "AI education"],
  },
};

/** Structured data for the site itself, so a search result shows its name. */
export const siteJsonLd = {
  "script:ld+json": {
    "@context": "https://schema.org",
    "@type": "WebSite",
    name: site.brand,
    url: `${site.url}/`,
    inLanguage: "en",
    author: { "@type": "Person", name: "Bradley Ross", url: `${site.url}/about/` },
  },
};

/**
 * Title, description and link-preview tags for one page. `card` is a 1200 by 630 picture under
 * media/ made for link previews; with it the preview is the large kind.
 */
export function pageMeta(title: string, description: string, path: string, card?: string) {
  const url = `${site.url}${path}`;
  const image = card ? `${site.url}/media/${card}` : `${site.url}${site.previewImage}`;
  return [
    { title },
    { name: "description", content: description },
    { tagName: "link", rel: "canonical", href: url },
    { tagName: "link", rel: "alternate", type: "text/markdown", href: `${site.url}${markdownPath(path)}` },
    { property: "og:type", content: "website" },
    { property: "og:site_name", content: site.brand },
    { property: "og:title", content: title },
    { property: "og:description", content: description },
    { property: "og:url", content: url },
    { property: "og:image", content: image },
    ...(card ? [{ property: "og:image:width", content: "1200" }, { property: "og:image:height", content: "630" }] : []),
    { name: "twitter:card", content: card ? "summary_large_image" : "summary" },
  ];
}

/**
 * Structured data (schema.org) for one tool: what it is, that it is free, who made it, and where it
 * sits on the site. Plain facts from the tool's entry, so a search engine or an AI assistant does not
 * have to infer them from the prose. No ratings and no counts: there are none to report.
 */
export function toolJsonLd(t: Tool, description: string) {
  const url = `${site.url}/tools/${t.slug}/`;
  return [
    {
      "script:ld+json": {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        name: t.name,
        description,
        url,
        ...(t.card ? { image: `${site.url}/media/${t.card}` } : {}),
        applicationCategory: "BusinessApplication",
        operatingSystem: "Any",
        isAccessibleForFree: true,
        offers: { "@type": "Offer", price: "0", priceCurrency: "USD" },
        license: "https://www.apache.org/licenses/LICENSE-2.0",
        author: { "@type": "Person", name: site.labels.author, url: `${site.url}/about/` },
        sameAs: [t.readme],
      },
    },
    {
      "script:ld+json": {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        itemListElement: [
          { "@type": "ListItem", position: 1, name: site.brand, item: `${site.url}/` },
          { "@type": "ListItem", position: 2, name: "Practical AI", item: `${site.url}/tools/` },
          { "@type": "ListItem", position: 3, name: t.name, item: url },
        ],
      },
    },
  ];
}

/**
 * Structured data for a page's questions (schema.org FAQPage), so a search engine or an AI assistant
 * reads each question with its answer. The answers are the ones on the page.
 */
export function faqJsonLd(items: { q: string; text: string }[]) {
  if (!items.length) return [];
  return [{
    "script:ld+json": {
      "@context": "https://schema.org",
      "@type": "FAQPage",
      mainEntity: items.map((x) => ({ "@type": "Question", name: x.q, acceptedAnswer: { "@type": "Answer", text: x.text } })),
    },
  }];
}
