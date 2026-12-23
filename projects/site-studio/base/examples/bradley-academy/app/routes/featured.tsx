import type { Route } from "./+types/featured";
import prompts from "../content/generated/prompts.json";
import { featured, site } from "../content/site";
import { PromptCard } from "../components/PromptCard";
import { Screen } from "../components/Featured";
import { SplitText } from "../components/SplitText";
import { pageMeta } from "../lib/meta";
import { pageHref } from "../lib/paths";

export const meta: Route.MetaFunction = () => pageMeta(featured.title, featured.description, `${featured.path}/`, featured.card);

/**
 * The featured explainer: the hook, the explainer itself behind one play control, what it shows, and
 * the prompt to build one like it. The words are in site.ts; the prompt is the plan's own.
 */
export default function Featured() {
  return (
    <>
      <section className="feature-hero" aria-labelledby="hero-h">
        <div className="letterbox top" data-letterbox aria-hidden="true" />
        <div className="letterbox bottom" data-letterbox aria-hidden="true" />
        <div className="wrap">
          <p className="hero-kicker" data-cine-after="0">{featured.kicker}</p>
          <SplitText as="h1" id="hero-h" className="feature-title" cine="title" text={featured.hook} />
          <p className="hero-lead" data-cine-after="1">{featured.lead}</p>
          <div className="feature-stage" data-cine-after="2">
            <Screen />
            <p className="stage-caption">
              <a href={pageHref(featured.explainer) + featured.start}>{featured.fullScreen}</a>
            </p>
          </div>
        </div>
      </section>

      <section className="idea" aria-labelledby="watching-h">
        <div className="wrap" data-cine="reveal">
          <h2 id="watching-h" className="results-h" data-cine-item>{featured.watching.heading}</h2>
          <ul className="gets">
            {featured.watching.points.map((p) => <li key={p.title} data-cine-item><h3>{p.title}</h3><p>{p.text}</p></li>)}
          </ul>
        </div>
      </section>

      <section className="take" id="build" aria-labelledby="build-h">
        <div className="wrap feature-build">
          <div data-cine="reveal">
            <h2 id="build-h" data-cine-item>{featured.how.heading}</h2>
            <p className="reel-lead" data-cine-item>{featured.how.lead}</p>
            <div data-cine-item><PromptCard prompt={prompts.featured} label={site.labels.copyPrompt} /></div>
            <p className="start-note" data-cine-item><span className="status-word">{featured.status.label}</span> {featured.status.text}</p>
          </div>
          <div className="feature-steps" data-cine="reveal">
            <h3 data-cine-item>{featured.how.stepsHeading}</h3>
            <ol>
              {featured.how.steps.map((s) => <li key={s} data-cine-item>{s}</li>)}
            </ol>
            <p data-cine-item><a href={featured.plan}>{featured.how.planLink}</a></p>
          </div>
        </div>
      </section>
    </>
  );
}
