// Site-wide words: the brand, the home page and About Bradley.
// Facts come from the repository's root README. Change them there first.

export const site = {
  brand: "Bradley Academy",
  product: "Bradley Ross, Senior Agentic Engineer and Research Lead",
  url: __SITE_URL__,
  source: "https://github.com/bar181/practical-ai",
  sourceLabel: "bar181/practical-ai",
  linkedin: "https://www.linkedin.com/in/bradaross/",
  // Bradley's company: agentic software for startups. Its own site, deployed separately.
  wisegeo: __WISEGEO_URL__,
  previewImage: "/media/shared/bradley-ross-avatar.webp",
  // Words used across pages, so a new site changes them here and nowhere else.
  labels: {
    presents: "Practical AI, from Bradley Academy",
    author: "Bradley Ross",
    authorKicker: "Meet the instructor",
    authorPhoto: "shared/bradley-ross.jpg",
    // The illustrated avatar, Bradley with a robot assistant: used where the page is about teaching.
    authorAvatar: "shared/bradley-ross-avatar.webp",
    footerTagline: "Agentic systems, deterministic AI research, and teaching at every level",
    licence: "Free to use, change and share under the Apache 2.0 licence. All examples use invented businesses and data.",
    worksIn: "Free. Paste it into the chatbot you already use.",
    homeTitle: "Practical AI: free tools for the jobs you repeat",
    seeTools: "See the tools",
    toolsListName: "Every tool",
    sourceLink: "The tools on GitHub",
    agentsLink: "For AI agents (llms.txt)",
    builtWith: "Built with Site Studio, in React, published by GitHub Pages.",
    operator: "Bradley Academy is operated by WiseGeo Inc., a federally incorporated Canadian company.",
    // A tool page: the output on the first screen, then two actions.
    copyPrompt: "Copy the prompt",
    seeDetails: "See the details",
    openLive: "Open the live page",
    showWhole: "Show all of it",
    showLess: "Show less",
    pauseDemo: "Pause the demo",
    playDemo: "Play the demo",
    startPrompt: "Use this prompt to get started",
    startPlay: "Play it now",
    startDetails: "The details, for you and your agents",
    forYou: "For you",
    forAgents: "For your agents",
    fullGuide: "The full guide",
    onGitHub: "On GitHub",
    explainer: "The explainer page",
    agentsNote: "Instructions for an AI agent",
    skillNote: "The skill, in the open Agent Skills format",
    indexNote: "The index of every tool",
    // The three ways to use a tool. The names and their order are the same on every tool page.
    levelNames: { "1": "Instant experience", "2": "Assistant capability", "3": "Engineering toolkit" },
    waysTo: "Three ways to use",
    seeWays: "Three ways to use it",
    tryNow: "Try it now",
    noSetup: "No setup",
    before: "Before",
    after: "After",
    onThisPage: "On this page",
    tryDemos: "Try all three yourself",
  },
  description:
    "Practical AI, free tools from Bradley Academy: expert work from the AI you already use, on the jobs you repeat. Paste one prompt into Claude, ChatGPT or Gemini to start.",
};

// The Practical AI page: every tool with a picture of what it makes, then one prompt to start.
export const home = {
  title: "Expert work from the AI you already use.",
  lead: "Free tools for the jobs you repeat. Each one is a prompt you paste into Claude, ChatGPT or Gemini.",
  // The idea behind every tool, as three short points.
  idea: {
    heading: "Three ways to use every tool",
    statement: "Experience it in one message. Use it every week with your assistant. Build it into your own systems.",
    points: [
      { title: "Instant experiences", text: "One message in the chat you already use, on your own work. No setup." },
      { title: "Assistant capabilities", text: "A skill your chatbot or personal assistant keeps for the work you repeat, asked for in plain words." },
      { title: "An engineering toolkit", text: "Skills, checkers and components for developers and coding agents to build with." },
    ],
  },
  starter: {
    heading: "Not sure where to start?",
    text: "Paste this into Claude, ChatGPT or Gemini. Your chatbot reads the tools and makes you a page on how they could help in your work.",
  },
};

export const practical = {
  // Every tool, grouped by what the visitor needs. Each slug appears once.
  categories: {
    heading: "Eighteen tools. One job each.",
    lead: "Each card shows what the tool makes. Open one to see it, then copy its prompt.",
    groups: [
      { id: "writing", name: "Writing and communication", slugs: ["meeting-notes-to-actions", "write-in-my-voice", "weekly-status-update", "tone-studio", "document-to-action-brief"] },
      { id: "websites", name: "Websites, design and business productivity", slugs: ["artifact-studio", "cinematic-explainer", "web-sections", "site-studio", "website-audit", "rare-find"] },
      { id: "research", name: "Research and agentic engineering", slugs: ["research-brief", "decision-support", "rubric-reviewer", "gist-publisher", "agentic-process", "learnings-database", "practical-ai-guide"] },
    ],
  },
  // Six outputs for the opening scene, in the order shown.
  wall: ["artifact-studio", "meeting-notes-to-actions", "website-audit", "tone-studio", "research-brief", "web-sections"],
  classroom: { text: "My open-source teaching work: the tools I build from what I teach.", link: "About Bradley" },
};

// The featured explainer: a band on the tools page, and its own page. Facts come from
// the plan, workshop/plans/cinematic-explainer/README.md; the prompt is read from it by scripts/sync.mjs.
export const featured = {
  path: "/featured/cosmic-zoom",
  explainer: "/featured/cosmic-zoom.html",
  start: "",
  plan: "https://github.com/bar181/practical-ai/tree/main/workshop/plans/cinematic-explainer",
  kicker: "Featured: a cinematic explainer",
  hook: "How small can anything be? Zoom from the Planck length to the edge of the observable universe.",
  lead: "38 stops, a narrator you can hear, music made in your browser, and every picture drawn in code, in one page made with AI. Watch it, then build one about your own topic.",
  play: "Start the journey",
  build: "Build one like it",
  fullScreen: "Open it full screen",
  poster: "featured/poster.webp",
  frameTitle: "Cosmic Zoom: from the Planck length to the observable universe",
  title: "Cosmic Zoom: a cinematic explainer you can build",
  description: "Zoom from the Planck length to the edge of the universe in 38 stops, in one page made with AI. Watch it, then copy one prompt to build your own.",
  card: "featured/social.jpg",
  watching: {
    heading: "What you are watching",
    points: [
      { title: "One journey, 38 stops", text: "From 1.6 × 10⁻³⁵ m to about 93 billion light-years, every stop compared with you, at 1.7 m." },
      { title: "Drawn and scored in code", text: "No image or sound files: the page draws all 38 pictures and plays its own music, in one 83 KB file." },
      { title: "You set the pace", text: "Pause, step, jump to any stop or share a link to one. Narration and music are on, and start with your first tap. It works on a phone and with motion off." },
    ],
  },
  how: {
    heading: "Build one like it",
    lead: "Paste this into Claude, ChatGPT or Gemini. Your chatbot shows you the example, then outlines the steps to build one about your topic.",
    stepsHeading: "The eight steps",
    steps: [
      "Pick one journey, and the question that opens it.",
      "Write the stops as data, with a source for every number.",
      "Check the facts before anything is drawn.",
      "Write the narration in story order.",
      "Choose the pictures: drawn in code, your photos, or generated.",
      "Build the stage: the picture, the facts and the controls.",
      "Add the camera: smooth moves, and stills with motion off.",
      "Check it on a phone, then share the link.",
    ],
    planLink: "The plan, with the workflow, picture options and skills",
  },
  status: { label: "Plan", text: "A plan for a new tool. The example is finished, and its figures were checked against sources by AI on 23 December 2026. The starter prompt has not yet been tried by a person." },
};

type Step = { step: string; title: string; text: string; link?: { href: string; label: string } };

export const about = {
  title: "Bradley Ross",
  role: "I lead research in deterministic AI, build agentic systems with companies, and teach at every level. Behind it are twenty-five years of software, from the first MVP to global production.",
  lead: "Bradley Ross is a Harvard University graduate and a software architect and developer of twenty-five years, a specialist in data prediction and advanced data science, and today an agentic engineer who leads research in deterministic AI and teaches it at every level.",
  specialty: "My specialties are data prediction and deterministic AI, with research into AI that keeps what it learns and carries it into new problems.",
  // One line of work, from open code to the classroom.
  kicker: "About",
  pathHeading: "Research it. Build it. Teach it.",
  pathLead: "One line of work. What I research shapes what I build with companies, and both become what I teach.",
  pathButton: "See the work",
  credentialsHeading: "Credentials",
  record: {
    heading: "The path here",
    lead: "Twenty-five years, from the numbers to the machines that work with them.",
    steps: [
      { when: "Finance", title: "Accountant", text: "A management accountant (CMA) first: numbers, controls and audit trails." },
      { when: "At 27", title: "Self-taught programmer", text: "Taught myself to program, then automated analysis at large scale." },
      { when: "25 years", title: "Software architect and developer", text: "Architected and built software for companies, from the first MVP to global production, specializing in data prediction and advanced data science." },
      { when: "2016", title: "Founded WiseGeo", text: "Targeted marketing tools and customer data platforms, then practical AI for companies." },
      { when: "2026", title: "Harvard ALM, Digital Media Design", text: "Completed in May 2026, alongside ten terms as a Harvard CS50 Teaching Fellow." },
      { when: "Now", title: "Agentic engineering and research", text: "Deterministic agentic systems, built and researched: AISP and BAR Observatory. Claude Certified Architect, Professional." },
    ],
  },
  whyHeading: "Connect",
  contactButton: "Connect on LinkedIn",
  metaDescription: "About Bradley Ross: research lead in deterministic AI, builder of agentic systems with companies, and teacher at every level, with 25 years in software.",
  pipeline: <Step[]>[
    {
      step: "Open core",
      title: "AISP, a math-first language for instructions",
      text: "AISP is a specification protocol written in mathematics, so an AI agent reads an instruction the same way every time. Its open core is free under the MIT licence: the specification, a validator and converter, and a Rust crate.",
      link: { href: "https://github.com/bar181/aisp-open-core", label: "AISP open core on GitHub" },
    },
    {
      step: "Research",
      title: "Deterministic AI, and AI that transfers what it learns",
      text: "Every well-formed AISP document parses to exactly one syntax tree, and one AISP specification gave two models from two vendors the same story. BAR Observatory, a deterministic flight recorder and memory for agent sessions, rebuilds the same report byte for byte. I lead advanced agentic research on deterministic AI and speak on it as a keynote speaker.",
      link: { href: "https://github.com/bar181/bar-observatory", label: "BAR Observatory on GitHub" },
    },
    {
      step: "Client work",
      title: "Agentic systems, from MVP to production",
      text: "I founded WiseGeo in 2016, first for targeted marketing tools and customer data platforms, now for agentic software and practical AI. We build with startups, and help companies find, build and adopt what works.",
      link: { href: __WISEGEO_URL__, label: "Work with WiseGeo" },
    },
    {
      step: "Teaching",
      title: "Teaching both ends of the field",
      text: "Teaching at every level: Practical AI for business people, my open-source tools and 14 courses delivered to more than 900 students across over 40 cohorts; ten terms as a Harvard CS50 Teaching Fellow; and advanced agentic engineering for senior engineers, through the Agentics Foundation and Agentic Learning Labs.",
    },
  ],
  credentials: [
    { title: "Harvard", text: "ALM in Digital Media Design, with a 4.0 in every class and a capstone nominated for capstone of the graduating class. A Graduate Programming Certificate. Ten terms as a CS50 Teaching Fellow." },
    { title: "Anthropic", text: "Claude Certified Architect, Professional." },
    { title: "Agentics Foundation", text: "Founding Director, Treasurer and Education Director of a global foundation, now in 60 locations, that helps people build the skills for better jobs." },
    { title: "WiseGeo", text: "Founder, since 2016. WiseGeo helps companies find, build and adopt practical AI. Bradley Academy is operated by WiseGeo Inc., a federally incorporated Canadian company." },
    { title: "Twenty-five years", text: "Software architecture and development from MVP to global production, data prediction and advanced data science, now agentic engineering. A former CMA." },
  ],
  why: "Founding Director of the Agentics Foundation, a global community of more than 100,000 agentic developers, researchers and builders. Additional research capabilities and technical findings are available for discussion with qualified research partners. Connect on LinkedIn with a short note.",
  contact: "More information, training or feedback: connect on LinkedIn.",
  workWith: "Building agentic software? WiseGeo, my company, builds it with startups, from MVP to production.",
  workWithLink: "Work with WiseGeo",
};
