import type { ToolSlug } from "./slugs";

/**
 * A picture from the repository. `src` is relative to the site's media folder. With `href`, the picture
 * opens the live page it shows, and its caption names that page. With `newTab`, that page opens in a new tab.
 */
export type Picture = { src: string; alt: string; caption?: string; width?: number; height?: number; href?: string; newTab?: boolean };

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

/** One question and its answer, read from a README's Questions section by scripts/sync.mjs. `text` is the plain answer, for structured data. */
export type Question = { q: string; a: GuideBlock[]; text: string };

/** A guide from a project's guides/ folder, read by scripts/sync.mjs. Each one is a tab on the tool page. */
export type GuideDoc = { id: string; label: string; title: string; lead: Inline[] | null; blocks: GuideBlock[] };

/**
 * One way to use a tool, from its project's _build/site.json (projects/agentic-process/base/LEVELS.md),
 * read by scripts/sync.mjs. The levels are about who is using the tool: 1 everyone, at once; 2 business
 * users and their AI assistants, every week; 3 agentic developers, inside their systems.
 */
export type Level =
  | { n: "1" | "2" | "3"; applies: false; reason: string }
  | {
      n: "1" | "2" | "3";
      applies: true;
      title: string;
      headline: string;
      line: string;
      audience: string;
      configuration: string;
      cta: string;
      how?: string;
      tab: string | null;
      demos: Demo[];
      demoPage?: string;
      evidence: { status: string; text: string };
    };
export type Levels = { name: string; levels: Level[] };
/** One Level 1 demonstration: the same artifact before and after, from a recorded run, and its live page. */
export type Demo = { name: string; before: Shot; after: Shot; href?: string; caption?: string };

/** One capture of what a tool makes: a real reply or a real page. `name` labels it on the page. `newTab` opens its live page in a new tab. */
export type Shot = { name: string; src: string; alt: string; href?: string; newTab?: boolean };

/**
 * What the first screen of a tool page shows: the tool's output, never a mood picture.
 * - compare: the same content without the tool and with it, as phone captures; a switch when there is more than one "after".
 * - screens: two or three phone captures side by side.
 * - window: one capture in a window; a switch when there is more than one.
 * A capture with a video beside it (see generated/pictures.json) plays as a video that one button pauses.
 */
export type Stage =
  | { kind: "compare"; caption: string; before: Shot; after: Shot[] }
  | { kind: "screens"; caption: string; shots: Shot[] }
  | { kind: "window"; caption: string; shots: Shot[] };

/**
 * One tool. Its page is short on purpose: the promise, the output, three things you get, the tools it
 * works best with, then two actions: the prompt, and the details for a person and for their agents.
 * Detail belongs in the project folder, a guide or a tab, not here.
 */
export type Tool = {
  slug: ToolSlug;
  name: string;
  /** The value in one line, from the visitor's side. It is the page's main heading. */
  promise: string;
  /** One short sentence under it: who it is for, or what goes in and what comes out. */
  sub: string;
  /** Plain words for a card on the tools page. */
  cardLine: string;
  /** The whole page title for search and link previews: 60 characters at most, the main words first. */
  title: string;
  /** The description under the title in a search result: about 150 characters, ending on what to do. */
  description: string;
  /** A 1200 by 630 picture under media/ for link previews. */
  card?: string;
  /** The output, on the first screen. */
  stage: Stage;
  /** The animated how-it-works drawing from the README. */
  how: { src: string; alt: string };
  /** Who it is for, in one line. */
  who: string;
  /** An everyday comparison, in one sentence: "Think of it as ...". */
  analogy: string;
  /**
   * Why it matters: three things you get, each with the gain it brings (`gain`: a few words such as
   * "Saves time", "Fewer mistakes" or "Better quality"). With a picture on each, they show as picture cards.
   */
  gets: { gain: string; title: string; text: string; picture?: Picture }[];
  /** The tools it works best with, for more advanced use: three at most. */
  pairs: { slug: ToolSlug; text: string }[];
  /** `check` is what to do with the result. `tested` says where it was tried. `play` replaces the prompt for a game. */
  tryIt: { check: string; tested: string; play?: { href: string; label: string; newTab?: boolean }[] };
  notDo: string[];
  status: { date: string; label: string; text: string };
  /** The project's folder on GitHub. */
  readme: string;
  /** The skill file, as a path inside the project folder. A tool without one leaves it out. */
  skill?: string;
  explainer?: string;
  /** Detail tabs after the overview: real examples and how it was tested. */
  tabs: Tab[];
};
