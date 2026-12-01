import { Link } from "react-router";
import type { Route } from "./+types/practical-ai";
import prompts from "../content/generated/prompts.json";
import questionsByTool from "../content/generated/questions.json";
import { home, practical, site } from "../content/site";
import { tools } from "../content/tools";
import type { Question, Tool } from "../content/types";
import { Glyph } from "../components/Glyph";
import { PromptCard } from "../components/PromptCard";
import { SplitText } from "../components/SplitText";
import { media, pageHref } from "../lib/paths";
import { pictureInfo } from "../lib/pictures";
import { faqJsonLd, pageMeta } from "../lib/meta";
import { Questions } from "../components/Questions";

const bySlug = (slug: string): Tool => {
  const t = tools.find((x) => x.slug === slug);
  if (!t) throw new Error(`No tool "${slug}"`);
  return t;
};

/** A tool's card picture: a still of what it makes, written by workshop/tools/make_cards.py. */
const cardPicture = (slug: string) => media(`${slug}/card.webp`);

// The repository README's questions, read by scripts/sync.mjs.
const faq = (questionsByTool as unknown as Record<string, Question[]>)["practical-ai"] ?? [];

export const meta: Route.MetaFunction = () =>
  [...pageMeta(site.labels.homeTitle, site.description, "/tools/"), ...faqJsonLd(faq)];

/**
 * The Practical AI page. A featured tool comes first, with a still of what it makes that opens its live
 * page in a new tab. Then every tool shows a picture of what it makes, so a visitor sees the output
 * before opening anything. Then one prompt to start with, and the idea in three short points.
 */
export default function PracticalAI() {
  const f = practical.featured;
  const star = bySlug(f.slug);
  const still = pictureInfo(f.picture.src);
  return (
    <>
      {/* Featured: one tool in the spotlight, before the opening scene */}
      <section className="featured" aria-labelledby="featured-h">
        <div className="wrap featured-grid">
          <div className="featured-copy">
            <p className="featured-kicker" data-cine-after="0"><span className="featured-badge">{f.kicker}</span>{f.tag}</p>
            <h2 id="featured-h" className="featured-title" data-cine-after="0"><Glyph slug={star.slug} /><span>{star.name}</span></h2>
            <p className="featured-promise" data-cine-after="1">{star.promise}</p>
            <p className="featured-line" data-cine-after="1">{f.text}</p>
            <div className="actions" data-cine-after="2">
              <a className="btn btn-light" href={pageHref(f.film.href)} target="_blank" rel="noopener">
                {f.film.label}<span className="sr-only"> ({f.newTab})</span>
              </a>
              <Link className="btn btn-ghost" to={`/tools/${star.slug}`} viewTransition>{f.more}</Link>
            </div>
          </div>
          {/* The still is the film's own first screen; the whole picture is a link to the film. */}
          <a className="featured-screen" href={pageHref(f.film.href)} target="_blank" rel="noopener" data-cine-after="2">
            <span className="featured-frame">
              <img src={media(f.picture.src)} alt="" width={still.width} height={still.height} decoding="async" fetchPriority="high" />
              <span className="featured-play" aria-hidden="true">
                <svg viewBox="0 0 48 48"><path d="M19 14l16 10-16 10z" fill="currentColor" /></svg>
              </span>
            </span>
            <span className="featured-caption">
              <strong>{f.picture.title}</strong>
              <span>{f.picture.caption}</span>
              <span className="sr-only"> ({f.newTab})</span>
            </span>
          </a>
        </div>
      </section>

      {/* Opening scene: the promise, beside six things the tools made */}
      <section className="tools-hero" aria-labelledby="hero-h">
        <div className="letterbox top" data-letterbox aria-hidden="true" />
        <div className="letterbox bottom" data-letterbox aria-hidden="true" />
        <div className="wrap tools-hero-grid">
          <div>
            <p className="hero-kicker" data-cine-after="0">{site.labels.presents}</p>
            <SplitText as="h1" id="hero-h" className="tools-hero-title" cine="title" text={home.title} />
            <p className="hero-lead" data-cine-after="1">{home.lead}</p>
            <div className="actions" data-cine-after="2">
              <a className="btn btn-light" href="#all-tools">{site.labels.seeTools}</a>
              <a className="btn btn-ghost" href="#start">Get the starter prompt</a>
            </div>
          </div>
          <ul className="wall" aria-label="What the tools make" data-cine="reveal">
            {practical.wall.map((slug) => {
              const t = bySlug(slug);
              return (
                <li key={slug} data-cine-item>
                  <Link to={`/tools/${t.slug}`} viewTransition>
                    <img src={cardPicture(slug)} alt="" width={640} height={480} decoding="async" />
                    <span>{t.name}</span>
                  </Link>
                </li>
              );
            })}
          </ul>
        </div>
      </section>

      {/* Every tool, with a picture of what it makes */}
      <section className="tool-groups" id="all-tools" aria-labelledby="groups-h">
        <div className="wrap">
          <div className="section-head" data-cine="reveal">
            <h2 id="groups-h" data-cine-item>{practical.categories.heading}</h2>
            <p className="reel-lead" data-cine-item>{practical.categories.lead}</p>
          </div>
          {practical.categories.groups.map((g) => (
            <section key={g.id} className="tool-group" id={`group-${g.id}`} aria-labelledby={`group-${g.id}-h`}>
              <h3 id={`group-${g.id}-h`}>{g.name}</h3>
              <ul className="tool-cards" data-cine="reveal">
                {g.slugs.map((slug) => {
                  const t = bySlug(slug);
                  return (
                    <li key={slug} data-cine-item>
                      <Link to={`/tools/${t.slug}`} viewTransition>
                        {/* The picture is a glimpse of what the tool makes; the words beside it name it. */}
                        <img src={cardPicture(slug)} alt="" width={640} height={480} loading="lazy" decoding="async" />
                        <span className="tool-card-name"><Glyph slug={t.slug} className="glyph glyph-sm" /><strong>{t.name}</strong></span>
                        <span className="tool-card-line">{t.cardLine}</span>
                      </Link>
                    </li>
                  );
                })}
              </ul>
            </section>
          ))}
        </div>
      </section>

      {/* The three offerings in one line, its words lighting up as it passes */}
      <section className="statement statement-short" data-cine="words" data-short aria-labelledby="offer-h">
        <div className="wrap statement-inner">
          <h2 id="offer-h" className="sr-only">{home.idea.heading}</h2>
          <SplitText className="statement-text" text={home.idea.statement} />
        </div>
      </section>

      {/* One prompt to start with */}
      <section className="take" id="start" aria-labelledby="starter-h">
        <div className="wrap narrow" data-cine="reveal">
          <h2 id="starter-h" data-cine-item>{home.starter.heading}</h2>
          <p className="reel-lead" data-cine-item>{home.starter.text}</p>
          <div data-cine-item><PromptCard prompt={prompts.starter} label="Copy the starter prompt" /></div>
        </div>
      </section>

      {/* The idea behind every tool */}
      <section className="idea" aria-labelledby="idea-h">
        <div className="wrap" data-cine="reveal">
          <h2 id="idea-h" className="results-h" data-cine-item>{home.idea.heading}</h2>
          <div data-cine="draw" aria-hidden="true"><span className="offer-line" data-cine-line data-axis="x" /></div>
          <ul className="gets">
            {home.idea.points.map((p) => <li key={p.title} data-cine-item><h3>{p.title}</h3><p>{p.text}</p></li>)}
          </ul>
          <p className="idea-credit" data-cine-item>{practical.classroom.text} <Link to="/about" viewTransition>{practical.classroom.link}</Link></p>
        </div>
      </section>

      <section className="page-faq" aria-label="Questions">
        <div className="wrap"><Questions items={faq} id="tools-faq" /></div>
      </section>
    </>
  );
}
