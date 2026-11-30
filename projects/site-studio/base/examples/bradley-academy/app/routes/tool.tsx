import type { Route } from "./+types/tool";
import prompts from "../content/generated/prompts.json";
import guidesByTool from "../content/generated/guides.json";
import questionsByTool from "../content/generated/questions.json";
import levelsByTool from "../content/generated/levels.json";
import { site } from "../content/site";
import { getTool } from "../content/tools";
import type { GuideDoc, Levels, Question } from "../content/types";
import { ToolPage } from "../components/ToolPage";
import { faqJsonLd, pageMeta, toolJsonLd } from "../lib/meta";

export const meta: Route.MetaFunction = ({ params }) => {
  const t = getTool(params.slug);
  if (!t) return [{ title: `Not found | ${site.brand}` }];
  return [...pageMeta(t.title, t.description, `/tools/${t.slug}/`, t.card), ...toolJsonLd(t, t.description), ...faqJsonLd(questionsFor(t.slug))];
};

// The guides scripts/sync.mjs read from each project's guides/ folder. Most tools have none yet.
const guidesFor = (slug: string) => (guidesByTool as unknown as Record<string, GuideDoc[]>)[slug] ?? [];
// The questions scripts/sync.mjs read from each README's Questions section.
const questionsFor = (slug: string) => (questionsByTool as unknown as Record<string, Question[]>)[slug] ?? [];

// The three ways to use a tool, from its project's _build/site.json. Tools not yet moved to levels have none.
const levelsFor = (slug: string) => (levelsByTool as unknown as Record<string, Levels>)[slug] ?? null;

export default function ToolRoute({ params }: Route.ComponentProps) {
  const t = getTool(params.slug);
  if (!t) throw new Response("Not found", { status: 404 });
  return <ToolPage t={t} prompt={prompts[t.slug]} guides={guidesFor(t.slug)} questions={questionsFor(t.slug)} levels={levelsFor(t.slug)} />;
}
