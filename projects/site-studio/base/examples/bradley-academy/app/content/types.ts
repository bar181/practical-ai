import type { ToolSlug } from "./slugs";

/** One level of a tool: who it is for, their user story, and what the level does. */
export type Level = {
  level: 1 | 2 | 3;
  name: string;
  coreUser: string;
  story: string;
  does: string;
  setup: string;
  built: boolean;
};

/**
 * A picture from the repository. `src` is relative to the site's media folder. With `href`, the picture
 * opens the live page it shows, and its caption names that page.
 */
export type Picture = { src: string; alt: string; caption?: string; width?: number; height?: number; href?: string };

export type Block =
  | { kind: "text"; heading?: string; paras: string[] }
  | { kind: "picture"; picture: Picture; size?: "phone" | "wide" }
  | { kind: "gallery"; pictures: Picture[]; size?: "phone" | "wide" }
  | { kind: "frame"; src: string; title: string; caption: string; height: number }
  | { kind: "table"; caption: string; head: string[]; rows: string[][] }
  | { kind: "steps"; heading?: string; items: { title: string; text: string }[] }
  | { kind: "links"; heading: string; items: { href: string; label: string; note?: string }[] };

/** A tab after "About" on a tool page: real examples of the tool. */
export type Tab = { id: string; label: string; intro: string; blocks: Block[] };

/** One line of a guide: words, with bold, code and links. */
export type Inline =
  | { t: "text"; v: string }
  | { t: "code"; v: string }
  | { t: "strong" | "em"; c: Inline[] }
  | { t: "link"; href: string; c: Inline[] };

/** One block of a guide. A code block with no language is a prompt to paste into a chatbot. */
export type GuideBlock =
  | { t: "h"; level: 2 | 3; id: string; c: Inline[] }
  | { t: "p"; c: Inline[] }
  | { t: "ul" | "ol"; items: Inline[][] }
  | { t: "code"; lang: string; v: string }
  | { t: "pics"; pics: { src: string; alt: string; width?: number; height?: number; video?: boolean }[] }
  | { t: "table"; head: Inline[][]; rows: Inline[][][] };

/** A guide from a project's guides/ folder, read by scripts/sync.mjs. Each one is a tab on the tool page. */
export type GuideDoc = { id: string; label: string; title: string; lead: Inline[] | null; blocks: GuideBlock[] };

/**
 * One screen of the demo: a capture of a real page, and the live page it shows. `src` is the animated
 * WebP. With `video`, the page plays the light video made from it (the same name ending .webm and
 * .mp4, with a still ending -poster.webp), which can be paused.
 */
export type DemoScreen = { name: string; label: string; src: string; alt: string; href?: string; video?: boolean };

/**
 * The simpler tool page: the result on the first screen, one prompt, then the guides as tabs.
 * A tool with `simple` uses it; the others keep the longer About page until they are moved over.
 */
export type Simple = {
  /** The whole page title for search and link previews: 60 characters at most, the main words first. */
  title: string;
  /** The description under the title in a search result: about 150 characters, ending on what to do. */
  description: string;
  /** A 1200 by 630 picture under media/ for link previews. */
  card?: string;
  /** Without the tool, and with it: one `before` and one or more `after` to switch between. */
  demo: { caption: string; before: DemoScreen; after: DemoScreen[] };
  /** What you get: three outcomes at most, each with a picture that shows it. */
  gets: { title: string; text: string; picture: Picture }[];
  /** The animated how-it-works picture from the README. */
  how: Picture;
  /** What the try-it prompt made. */
  made: Picture & { href: string; caption: string; text: string; video?: boolean };
  /** Who each guide is for. `guide` is the guide's id: quick-start, business or engineers. */
  ways: { guide: string; who: string; text: string }[];
  /** Tools that work well with this one. */
  pairs: { href: string; label: string; text: string }[];
  faq: { q: string; a: string }[];
};

export type Tool = {
  slug: ToolSlug;
  name: string;
  /** Path under media/ to the tool's square icon, cut from its tile by scripts/sync.mjs. */
  icon: string;
  /** One line from the visitor's side. */
  promise: string;
  sub: string;
  /** Plain words for the home page card. */
  cardLine: string;
  coreIdea: string;
  analogy: string;
  whatItIs: string[];
  benefits: { title: string; text: string }[];
  design: { title: string; text: string }[];
  coreUser: string;
  levels: Level[];
  tryIt: { intro: string; after: string; promptKey: ToolSlug; primaryLabel: string; play?: { href: string; label: string }[] };
  notDo: string[];
  status: { date: string; label: string; text: string };
  readme: string;
  explainer?: string;
  /** For a tool that is one of a set: a short note and links to the others. */
  set?: { text: string; links: { href: string; label: string }[] };
  /** Show, don't tell: two or three picture cards in the About, right after the core idea. */
  /** With `href`, a card opens the live page its picture shows. */
  show?: { heading: string; cards: { picture: Picture; title: string; text: string; href?: string }[] };
  /**
   * A linked list in the About, such as Tone Studio's seven tones, each linking to its example. With a
   * `picture` (a still or capture of the page it opens), the list shows as a row of posters.
   */
  list?: { heading: string; intro?: string; items: { title: string; text: string; href: string; picture?: string }[] };
  tabs: Tab[];
  /** The simpler page. When set, the tool page shows this in place of the longer About. */
  simple?: Simple;
};
