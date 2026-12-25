// The words for Bradley's own pages: the home page and Research.
// A personal profile, not a services page: Bradley first (25 years building software, data
// prediction, agentic research), then the systems he built with evidence a reader can inspect,
// then teaching at every level and his public roles. Services are on WiseGeo.
// Research boundary: github.com/bar181/aisp-open-core and github.com/bar181/bar-observatory are
// public, so anything in them may be used, with a link and its limits; so is the ACL gist
// (gist.github.com/bar181/ecbc597fc9885810678e83f28e19b6a0), and so is the AISP milestone 2 film
// (youtube.com/watch?v=_vpwk-SB5oE, in assets/videos/; Bradley, 25 December 2026). Nothing beyond them: no
// proprietary architecture, learning processes, orchestration, optimisation, formulas, thresholds,
// settings or unpublished results. That work is discussed with research partners, never here.
// Position: senior agentic engineer and research lead (Bradley, 22 November 2026). He also allows
// "agentic architect". US spelling.
// 29 November 2026 (Bradley): both pages are short and for a business reader. The research is shown in
// two or three lines for each body of work: what is open to view, and that the primary research is
// closed, with a way to ask. The notation walk-through is gone.

// 22 December 2026 (Bradley): the pages lead with deterministic AI, then show the three parts together:
// research, client work and teaching. Show the standing with work and numbers a reader can check; never
// claim a rank such as "world leader" without an outside source for it.

export const contact = {
  linkedin: { href: "https://www.linkedin.com/in/bradaross/", label: "Connect on LinkedIn" },
  note: "Send a short note on your group and your interest.",
  partnerLine: "Additional research capabilities and technical findings are available for discussion with qualified research partners.",
};

// The research in brief: four bodies of work, two or three lines each, and whether each is open.
// Shown on the home page and on Research. Only what the two public repositories and the ACL gist already say.
// ACL added 22 December 2026 (Bradley). Its figure is from the gist's own "Limits" section: keep the limit with it.
export const works = [
  {
    id: "aisp",
    name: "AISP",
    status: "Open core",
    open: true,
    line: "A language for AI-to-AI instructions, written in formal mathematics. Its grammar gives every well-formed instruction exactly one parse.",
    proof: "The specification, a paper draft and a validator are public.",
    link: { href: "https://github.com/bar181/aisp-open-core", label: "View the open core" },
  },
  {
    id: "acl",
    name: "ACL",
    status: "Open guide",
    open: true,
    line: "Agentic Common Language: plain, exact English for work between people and AI agents. Like air traffic control, ordinary words, with agreed ways to say them.",
    proof: "A public guide with a prompt to paste and an optional checker. In my own small test, the checker held 36 of 48 planted mistakes. Not yet tested by an independent group.",
    link: { href: "https://gist.github.com/bar181/ecbc597fc9885810678e83f28e19b6a0", label: "Read the guide" },
  },
  {
    id: "bar",
    name: "BAR Observatory",
    status: "Open source",
    open: true,
    line: "A flight recorder and memory for coding agents. It records what an agent did, and lets the next agent ask what was already tried.",
    proof: "Sixteen Rust crates, with a script that reproduces its reports.",
    link: { href: "https://github.com/bar181/bar-observatory", label: "View the code" },
  },
  {
    id: "learn",
    name: "Agents that keep what they learn",
    status: "Closed",
    open: false,
    line: "My primary research: agents that keep what they learn and carry it into new problems.",
    proof: "Not published. No results are claimed here.",
    link: { href: "/research#contact", label: "Contact me for details" },
  },
] as const;

export const brand = {
  metaTitle: "Bradley Ross: deterministic AI research, systems and teaching",
  metaDescription:
    "Bradley Ross leads research in deterministic AI, builds agentic systems with companies, and teaches at every level. Creator of AISP, ACL and BAR Observatory.",

  hero: {
    kicker: "Senior agentic engineer and research lead",
    title: "Bradley Ross",
    lead: "I work on making AI agents predictable. I lead research in deterministic AI, build agentic systems with companies, and teach at every level, from business teams to senior engineers.",
    actions: [
      { href: "/research", label: "Explore research" },
      { href: "/tools", label: "See the tools" },
      { href: "https://www.linkedin.com/in/bradaross/", label: "Connect on LinkedIn" },
    ],
  },

  // The research showcase: Bradley's film of AISP's second milestone, on the screen of the opening
  // scene (Bradley, 25 December 2026). He made the film, published it on YouTube and cleared what it
  // says for these pages. Every figure here is one the film shows on screen, with the film's own
  // limits beside it ("single-computer pilot"). Nothing about how it works beyond what the film says.
  showcase: {
    // The film, its poster and its captions: assets/videos/<file>.mp4, -poster.webp and .en.vtt.
    file: "videos/aisp-milestone-2",
    kicker: "Now showing: AISP milestone 2",
    title: "Can one AI teach another?",
    line: "One student got the answers. One got the method. Then the teacher went offline.",
    stats: [
      { big: "36%", text: "solved alone, given the answers" },
      { big: "100%", text: "solved alone, given the method" },
    ],
    note: "18,000 trials each, in a single-computer pilot. A film of 2 minutes 40, with captions.",
    videoLabel: "Film: Can one AI teach another? AISP milestone 2",
    watch: { href: "https://www.youtube.com/watch?v=_vpwk-SB5oE", label: "Watch on YouTube" },
    repo: { href: "https://github.com/bar181/practical-ai/tree/main/assets/videos", label: "Find it on GitHub" },
  },
  // The same film on Research.
  showcaseHeading: "The research, on film",

  proof: [
    { strong: "Creator", rest: "of AISP, ACL and BAR Observatory" },
    { strong: "Research lead", rest: "in deterministic AI" },
    { strong: "25 years", rest: "architecting production software" },
    { strong: "900+ students", rest: "14 courses, over 40 cohorts" },
    { strong: "Harvard University", rest: "ALM, and ten terms teaching CS50" },
    { strong: "Keynote speaker", rest: "on deterministic AI" },
  ],

  // Three doors: the research, the systems built with it, and the teaching. The tools are the teaching, open.
  doors: {
    heading: "Research it. Build it. Teach it.",
    items: [
      { id: "research", title: "Research", text: "Deterministic AI: agents that read an instruction one way, leave a record, and keep what they learn.", link: { href: "/research", label: "See the research" } },
      { id: "architect", title: "Client work", text: "Agentic systems built with startups, from MVP to production, through my company, WiseGeo. Behind them are twenty-five years of software architecture.", link: { href: "/about", label: "See my background" } },
      { id: "tools", title: "Teaching", text: "Business teams, Harvard's CS50 and senior engineers. Seventeen free tools put what I teach to work.", link: { href: "/tools", label: "Try the tools" } },
    ],
    // The three tool outputs shown on the teaching door.
    toolCards: ["meeting-notes-to-actions", "artifact-studio", "website-audit"],
  },

  research: { heading: "The research, in brief", link: { href: "/research", label: "See the research" } },

  statement: "Most AI solves the same problem from scratch every time. My research is about machines that keep what they learn.",

  // Public roles, named.
  network: {
    heading: "Roles",
    items: [
      { role: "ALM graduate, and CS50 Teaching Fellow for ten terms", org: "Harvard University", text: "ALM in Digital Media Design, with a 4.0 in every class." },
      { role: "Founding Director, Treasurer and Education Director", org: "Agentics Foundation", text: "A global community of more than 100,000 agentic developers, researchers and builders.", link: { href: "https://agentics.org", label: "agentics.org" } },
      { role: "Instructor", org: "Agentic Learning Labs", text: "Advanced agentic engineering for senior developers and enterprise teams." },
      { role: "Keynote speaker", org: "Deterministic AI", text: "Talks on agents that behave the same way every time." },
    ],
  },


  // Questions a search engine or an AI assistant asks about Bradley, each answered first. Facts only from these pages.
  faq: [
    { q: "Who is Bradley Ross?", a: "Bradley Ross is a senior agentic engineer and research lead. He leads research in deterministic AI, builds agentic systems with companies through WiseGeo, and teaches at every level, after twenty-five years architecting software from the first MVP to global production. He is a Harvard ALM graduate and was a Harvard CS50 Teaching Fellow for ten terms." },
    { q: "What does Bradley Ross research?", a: "Deterministic AI: agents that read an instruction one way, leave a record of what they did, and keep what they learn. He created AISP, a language for AI-to-AI instructions written in formal mathematics, ACL, plain and exact English for people and AI agents, and BAR Observatory, a flight recorder and memory for coding agents. His primary research is closed." },
    { q: "What has he built that I can try?", a: "Practical AI: seventeen free, open-source tools that make the AI you already use do a job to a standard, from meeting notes to website audits. Each is a prompt you paste into Claude, ChatGPT or Gemini. AISP and BAR Observatory are open to view on GitHub." },
    { q: "How can a company work with Bradley Ross?", a: "Research partners can discuss the closed research: connect on LinkedIn with a short note on your group and your interest. For agentic software, his company WiseGeo builds it with startups, from MVP to production." },
  ],
  earlyAccess: {
    heading: "For research partners",
    text: "Additional research capabilities and technical findings are available for discussion with qualified research partners.",
  },
};

// Research: a short page for a business reader. What the work is, what is open to inspect, what is
// closed, and a few results a technical reviewer can check. Nothing beyond the two public repositories and the ACL gist.
export const research = {
  metaTitle: "Research: agents you can predict and inspect",
  metaDescription:
    "Bradley Ross leads research in deterministic AI: a formal language for AI instructions, a flight recorder and memory for agents, and agents that keep what they learn.",
  hero: {
    kicker: "Research",
    title: "Agents you can predict and inspect.",
    lead: "I lead research in deterministic AI: agents that read an instruction one way, leave a record of what they did, and keep what they learn. Parts are open to view. The primary research is closed.",
    actions: { open: "See the work", contact: "Contact me for details" },
  },
  works: { heading: "The work, in brief" },
  // What the work shows: each figure exactly as its public source states it, with a link to it. The
  // result a business reader can grasp comes first, with who scored it.
  shows: {
    heading: "What the work shows",
    items: [
      { big: "72 of 72", from: "two AI models, one meaning", text: "Gemini and GPT-5.5 read AISP documents with no glossary and recovered every decision point. A pilot, scored by the author.", href: "https://github.com/bar181/aisp-open-core/blob/main/evidence/head-to-head-llm-models/test-results-summary.md" },
      { big: "512 symbols", from: "a new language for AI instructions", text: "AISP is written in formal mathematics, so every well-formed instruction parses exactly one way.", href: "https://github.com/bar181/aisp-open-core" },
      { big: "15 theorems", from: "stated in the AISP paper draft", text: "The foundations are written as mathematics, with selected proofs, so other researchers can check them.", href: "https://github.com/bar181/aisp-open-core/blob/main/formal-papers/aisp-protocol.md" },
      { big: "16 crates", from: "BAR Observatory, in Rust", text: "An audit trail for AI agents. Its reports rebuild byte for byte from the same record.", href: "https://github.com/bar181/bar-observatory" },
    ],
  },
  // The background a company looks for first.
  background: {
    label: "Background",
    items: [
      { strong: "Harvard University", rest: "ALM, with a 4.0 in every class" },
      { strong: "CS50", rest: "Teaching Fellow for ten terms" },
      { strong: "Agentics Foundation", rest: "Founding Director and Education Director" },
      { strong: "Anthropic", rest: "Claude Certified Architect, Professional" },
      { strong: "Keynote speaker", rest: "on deterministic AI" },
      { strong: "25 years", rest: "architecting production software" },
    ],
  },
  faq: [
    { q: "What is deterministic AI?", a: "In Bradley Ross's research, deterministic AI means agents you can predict and inspect: an agent reads an instruction one way, leaves a record of what it did, and keeps what it learns for the next problem. AISP covers the first, BAR Observatory the second, and the closed research the third." },
    { q: "What is AISP?", a: "AISP is a language for AI-to-AI instructions, written in 512 symbols from formal mathematics. Its grammar gives every well-formed document exactly one parse, and its paper draft states 15 theorems. The open core, with the specification, a validator and the evidence, is on GitHub under the MIT licence." },
    { q: "What is ACL, Agentic Common Language?", a: "ACL is a way of writing plain, exact English for work between people and AI agents: one claim per sentence, exact values, and a clear mark on what is known, reported or assumed. It sits beside AISP: AISP is for formal rules and proofs, and ACL is for text that people read too. The guide is a free public gist. It has not been tested by an independent group." },
    { q: "What is BAR Observatory?", a: "BAR Observatory is a local-first flight recorder and memory for Claude Code. It records what an agent did, reports it without AI, and lets the next agent ask what was already tried. It is sixteen Rust crates on crates.io, and its reports rebuild byte for byte from the same record." },
    { q: "Is the research open source?", a: "Partly. The AISP open core, the ACL guide and BAR Observatory are public and free to inspect. The primary research, agents that keep what they learn and carry it into new problems, is closed. Additional findings are available for discussion with qualified research partners." },
  ],
  contact: {
    heading: "For research partners",
    text: "Additional research capabilities and technical findings are available for discussion with qualified research partners.",
  },
};
