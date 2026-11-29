import { Link } from "react-router";
import { site } from "../content/site";
import type { GuideDoc, Simple, Tool } from "../content/types";
import { media, pageHref } from "../lib/paths";
import { Blocks } from "./Blocks";
import { Clip } from "./Clip";
import { CopyButton } from "./CopyButton";
import { Demo } from "./Demo";
import { Glyph } from "./Glyph";
import { Guide } from "./Guide";
import { PromptCard } from "./PromptCard";
import { SmartLink } from "./SmartLink";
import { SplitText } from "./SplitText";
import { Tabs } from "./Tabs";

/** The first tab: what you get, how it works, one prompt, the guides, what it works with, and a few questions. */
function Overview({ t, s, prompt, guides }: { t: Tool; s: Simple; prompt: string; guides: GuideDoc[] }) {
  return (
    <div className="wrap simple">
      <section aria-labelledby="gets-h">
        <h2 id="gets-h">What you get</h2>
        <ul className="gets">
          {s.gets.map((g) => (
            <li key={g.title}>
              <img src={media(g.picture.src)} alt={g.picture.alt} width={g.picture.width} height={g.picture.height} loading="lazy" decoding="async" />
              <h3>{g.title}</h3>
              <p>{g.text}</p>
            </li>
          ))}
        </ul>
      </section>

      <section aria-labelledby="how-h">
        <h2 id="how-h">How it works</h2>
        <figure className="pic simple-how">
          <img src={media(s.how.src)} alt={s.how.alt} width={s.how.width} height={s.how.height} loading="lazy" decoding="async" />
        </figure>
      </section>

      <section aria-labelledby="try-h" id="try-it" className="simple-try">
        <div>
          <h2 id="try-h">Try it now</h2>
          <ol className="guide-steps-list">
            {site.labels.trySteps.map((step) => <li key={step}>{step}</li>)}
            <li>{t.tryIt.after}</li>
          </ol>
          <PromptCard prompt={prompt} label={site.labels.copyPrompt} />
        </div>
        <figure className="simple-made">
          {s.made.video
            ? <Clip src={s.made.src} alt={s.made.alt} width={s.made.width} height={s.made.height} />
            : <img src={media(s.made.src)} alt={s.made.alt} width={s.made.width} height={s.made.height} loading="lazy" decoding="async" />}
          <figcaption>
            <strong>{s.made.caption}</strong>
            <span>{s.made.text}</span>
            <a href={pageHref(s.made.href)}>Open the live page</a>
          </figcaption>
        </figure>
      </section>

      {guides.length ? (
        <section aria-labelledby="ways-h">
          <h2 id="ways-h">Pick your guide</h2>
          <ul className="ways">
            {guides.map((g) => {
              const way = s.ways.find((w) => w.guide === g.id);
              return (
                <li key={g.id}>
                  <a href={`#${g.id}`}>
                    {way ? <span className="ways-who">{way.who}</span> : null}
                    <strong>{g.label}</strong>
                    {way ? <span>{way.text}</span> : null}
                  </a>
                </li>
              );
            })}
          </ul>
        </section>
      ) : null}

      <section aria-labelledby="pairs-h">
        <h2 id="pairs-h">Works well with</h2>
        <ul className="link-cards">
          {s.pairs.map((p) => (
            <li key={p.href}><SmartLink href={p.href}><strong>{p.label}</strong><span>{p.text}</span></SmartLink></li>
          ))}
        </ul>
      </section>

      <section aria-labelledby="faq-h">
        <h2 id="faq-h">Questions</h2>
        <div className="faq">
          {s.faq.map((f) => <details key={f.q}><summary>{f.q}</summary><p>{f.a}</p></details>)}
        </div>
      </section>

      <p className="simple-status">
        <span className="status-word">{t.status.label}</span> {t.status.text}{" "}
        <a href={t.readme} rel="noopener">{site.labels.projectLink}</a>
      </p>
    </div>
  );
}

/**
 * The simpler tool page. The first screen shows the result, not a mood picture: the same content
 * without the tool and with it. Then one tab for the overview, one for each guide in the project's
 * guides/ folder, and one for the examples.
 *
 * The one piece of motion that plays by itself is the opening: the promise rises word by word, then
 * the designed screen lights up. The two screens are never hidden while that happens, so the first
 * picture a visitor sees is not held back by the animation.
 */
export function SimpleToolPage({ t, s, prompt, guides }: { t: Tool; s: Simple; prompt: string; guides: GuideDoc[] }) {
  const items = [
    { id: "overview", label: "Overview", content: <Overview t={t} s={s} prompt={prompt} guides={guides} /> },
    ...guides.map((g) => ({ id: g.id, label: g.label, content: <Guide doc={g} /> })),
    ...t.tabs.map((tab) => ({
      id: tab.id,
      label: tab.label,
      content: (
        <div className="wrap example-panel">
          <h2>{tab.label}</h2>
          <p className="section-lead">{tab.intro}</p>
          <Blocks blocks={tab.blocks} />
        </div>
      ),
    })),
  ];
  return (
    <>
      <section className="hero-simple" aria-labelledby="tool-h">
        <div className="wrap hero-simple-grid">
          <div className="hero-simple-top">
            <p className="crumb" data-cine-after="0"><Link to="/tools" viewTransition>Practical AI</Link></p>
            {/* One heading holds the name and the promise: the name alone says nothing to a search engine or a screen reader. */}
            <h1 id="tool-h">
              <span className="tool-title" data-cine-after="0"><Glyph slug={t.slug} /><span>{t.name}</span></span>
              <SplitText as="span" className="hero-simple-promise" cine="title" text={t.promise} once />
            </h1>
            <p className="hero-simple-sub" data-cine-after="1">{t.sub}</p>
          </div>
          <div className="hero-simple-actions" data-cine-after="2">
            <div className="actions">
              <CopyButton text={prompt} label={site.labels.copyPrompt} />
              <a className="btn btn-ghost" href="#try-it">{site.labels.readPromptFirst}</a>
            </div>
            <p className="status-line"><span className="status-word">{t.status.label}</span> {site.labels.worksIn}</p>
          </div>
          <Demo demo={s.demo} />
        </div>
      </section>
      <Tabs key={t.slug} items={items} label={`${t.name}: overview, guides and examples`} />
    </>
  );
}
