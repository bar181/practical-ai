import type { ToolSlug } from "../content/slugs";

// One brass line drawing per tool, in the style of a film's title-card ornament.
const paths: Record<string, string> = {
  // A page built from stacked blocks: the sections, in order
  "web-sections": "M12 6h24v36H12zM16 11h16M16 16h16v8H16zM16 28h4v5h-4zM22 28h4v5h-4zM28 28h4v5h-4zM16 37h16",
  // A speech bubble with lines of different lengths: the same facts, in another order
  "tone-studio": "M10 9h28a3 3 0 0 1 3 3v16a3 3 0 0 1-3 3H22l-8 7v-7h-4a3 3 0 0 1-3-3V12a3 3 0 0 1 3-3zM14 16h14M14 21h18M14 26h8",
  // A page with a spark: notes become a designed page
  "artifact-studio": "M13 8h16l8 8v24H13zM29 8v8h8M18 22h14M18 28h10M18 34h12M38 6l1.6 3.4L43 11l-3.4 1.6L38 16l-1.6-3.4L33 11l3.4-1.6z",
  // A document with a tick: what it asks of you
  "document-to-action-brief": "M12 6h18l8 8v28H12zM30 6v8h8M17 20h16M17 26h9M21 34l4 4 9-10",
  // A checklist with one flagged item: the action nobody agreed to
  "meeting-notes-to-actions": "M8 11l3 3 5-6M21 11h17M8 22l3 3 5-6M21 22h17M8 31h7v7H8zM21 35h8M35 30v13M35 30h7l-2 3 2 3h-7",
  // A pen over lines of writing: your draft, in your voice
  "write-in-my-voice": "M8 14h18M8 21h14M8 28h16M8 35h8M24 40v-5l14-14 5 5-14 14zM35 24l5 5",
  // An envelope with a tick: the week, reported
  "weekly-status-update": "M8 14h32v22H8zM9 15l15 11 15-11M34 8a5 5 0 1 0 0.01 0M31.5 8l2 2 3-3",
  // A small table under a magnifying glass: every cell read against its source
  "research-brief": "M7 9h26v26H7zM7 17h26M7 26h26M16 9v26M24 9v26M36 33a6 6 0 1 0 0.01 0M40.5 37.5l5 5M11 21l2 2 3-4",
  // A signpost with two arms, one ticked: a decision, defended
  "decision-support": "M24 6v36M18 42h12M10 10h18l4 4-4 4H10zM38 22H20l-4 4 4 4h18zM14 14l2 2 4-4",
  // A dial with a needle and tick marks: a score you can check
  "rubric-reviewer": "M24 26m-15 0a15 15 0 1 0 30 0a15 15 0 1 0 -30 0M24 26l8-8M24 11v3M9 26h3M36 26h3M18 38h12",
  // An open log book with a ribbon
  "learnings-database": "M24 12c-5-3-11-4-17-3v29c6-1 12 0 17 3 5-3 11-4 17-3V9c-6-1-12 0-17 3zM24 12v29M31 9v12l3-2 3 2V9",
  // Three linked steps: a job set up properly once
  "agentic-process": "M10 10h10v10H10zM28 28h10v10H28zM28 10h10v10H28zM20 15h8M33 20v8M15 20v13h13",
  // A browser window with an arrow going up: the page, published
  "site-studio": "M6 10h36v28H6zM6 16h36M10 13h1M14 13h1M18 13h1M24 34V22M18 27l6-6 6 6",
  // A browser window under a magnifying glass: the site, checked
  "website-audit": "M6 9h28v24H6zM6 15h28M10 20h12M10 25h8M35 31a6 6 0 1 0 0.01 0M39.5 35.5l5 5",
  // A speech bubble with a question mark: ask about any tool
  "practical-ai-guide": "M10 9h28a3 3 0 0 1 3 3v16a3 3 0 0 1-3 3H22l-8 7v-7h-4a3 3 0 0 1-3-3V12a3 3 0 0 1 3-3zM20 16a4 4 0 1 1 6 3.4c-1.2.8-2 1.6-2 3.1M24 26v.5",
  // A page with an arrow leaving it: the guide, published
  "gist-publisher": "M10 6h18l8 8v28H10zM28 6v8h8M16 33l14-14M22 19h8v8",
  // A week of five columns, one block over the line: what does not fit
  "plan-my-week": "M6 10h36v30H6zM6 17h36M13 6v7M35 6v7M12 22h5v6h-5zM21 22h5v10h-5zM30 22h5v4h-5zM12 34h5v3h-5zM34 31l7 7M41 31l-7 7",
  // A cut gem
  "rare-find": "M14 10h20l8 10-18 20L6 20zM6 20h36M18 10l-4 10 10 20 10-20-4-10M14 20h20",
};

export function Glyph({ slug, className = "glyph" }: { slug: ToolSlug | string; className?: string }) {
  return (
    <svg className={className} viewBox="0 0 48 48" fill="none" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
      {/* A tool without its own drawing gets a simple framed star */}
      <path d={paths[slug] ?? "M8 8h32v32H8zM24 14l2.6 6.4L33 21l-5 4.4 1.6 6.6L24 28.6 18.4 32l1.6-6.6-5-4.4 6.4-.6z"} />
    </svg>
  );
}
