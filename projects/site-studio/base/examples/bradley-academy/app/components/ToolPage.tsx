import { Link } from "react-router";
import { site } from "../content/site";
import { getTool } from "../content/tools";
import type { GuideDoc, Level, Levels, Question, Tool } from "../content/types";
import { media } from "../lib/paths";
import { pictureInfo } from "../lib/pictures";
import { BeforeAfter } from "./BeforeAfter";
import { Blocks } from "./Blocks";
import { CopyButton } from "./CopyButton";
import { Glyph } from "./Glyph";
import { Guide } from "./Guide";
import { PromptCard } from "./PromptCard";
import { Line } from "./Guide";
import { Questions } from "./Questions";
import { SmartLink } from "./SmartLink";
import { SplitText } from "./SplitText";
import { Stage } from "./Stage";
import { Tabs } from "./Tabs";
import { Ways } from "./Ways";

type DetailLink = { href: string; label: string; note?: string };

/** A file in the project folder, as GitHub shows it. */
const fileOnGitHub = (t: Tool, path: string) => `${t.readme.replace("/tree/", "/blob/")}/${path}`;

/** The details, split by who reads them: the person, and the agents working for them. */
function details(t: Tool, guides: GuideDoc[]): { you: DetailLink[]; agents: DetailLink[] } {
  const you: DetailLink[] = [
    ...(guides.length
      ? guides.map((g) => ({ href: `#${g.id}`, label: g.label }))
      : [{ href: t.readme, label: site.labels.fullGuide, note: site.labels.onGitHub }]),
    ...t.tabs.map((tab) => ({ href: `#${tab.id}`, label: tab.label })),
    ...(t.explainer ? [{ href: t.explainer, label: site.labels.explainer }] : []),
  ];
  const agents: DetailLink[] = [
    { href: fileOnGitHub(t, "AGENTS.md"), label: "AGENTS.md", note: site.labels.agentsNote },
    ...(t.skill ? [{ href: fileOnGitHub(t, t.skill), label: "SKILL.md", note: site.labels.skillNote }] : []),
    { href: "/llms.txt", label: "llms.txt", note: site.labels.indexNote },
  ];
  return { you, agents };
}

function DetailList({ heading, links }: { heading: string; links: DetailLink[] }) {
  return (
    <div>
      <h4>{heading}</h4>
      <ul className="detail-links">
        {links.map((l) => (
          <li key={l.href}><SmartLink href={l.href}><strong>{l.label}</strong>{l.note ? <span>{l.note}</span> : null}</SmartLink></li>
        ))}
      </ul>
    </div>
  );
}

/** The first tab: why it matters, how it works as a drawing, what it works best with, then the two actions. */
function Overview({ t, prompt, guides, questions, levels }: { t: Tool; prompt: string; guides: GuideDoc[]; questions: Question[]; levels: Levels | null }) {
  // The README's first question, "What is ...?", is the direct answer that opens the overview. The
  // questions the page already answers (who it is for, how to try it) are left out of the list below.
  const [answer, ...rest] = questions;
  const shown = rest.filter((x) => !/^(who is .* for\?|how do i try it\?)$/i.test(x.q));
  const how = pictureInfo(t.how.src);
  const pictured = t.gets.every((g) => g.picture);
  const d = details(t, guides);
  const play = t.tryIt.play;
  const first = levels?.levels.find((l): l is Extract<Level, { applies: true }> => l.n === "1" && l.applies);
  return (
    <div className="wrap tool-over">
      {levels ? <Ways name={levels.name} levels={levels.levels} agents={d.agents} /> : null}

      {first ? (
        <section aria-labelledby="try-h" className="tool-try" id="try-it">
          <h2 id="try-h">{site.labels.tryNow}</h2>
          <p className="section-lead">{first.how ?? first.line}</p>
          <div className={first.demos.length ? "try-grid" : "try-grid try-solo"} data-cine="reveal">
            {first.demos.length ? <BeforeAfter demos={first.demos} tool={t.name} page={first.demoPage} /> : null}
            <div className="try-prompt">
              <PromptCard prompt={prompt} label={site.labels.copyPrompt} />
              <p className="start-note">{t.tryIt.check}</p>
              <p className="start-note"><span className="status-word">{first.evidence.status.replace(/^./, (c) => c.toUpperCase())}</span> {first.evidence.text}</p>
            </div>
          </div>
        </section>
      ) : null}

      {answer ? (
        <section aria-labelledby="what-h" className="tool-answer">
          <h2 id="what-h">{answer.q}</h2>
          {answer.a.map((b, k) => (b.t === "p" ? <p key={k} className="answer-lead"><Line c={b.c} /></p> : null))}
        </section>
      ) : null}

      <section aria-labelledby="why-h">
        <h2 id="why-h">Why it matters</h2>
        <p className="why-lead">{t.analogy}</p>
        <p className="why-who"><strong>For:</strong> {t.who}</p>
        <ul className={pictured ? "gets gets-pictured" : "gets"} data-cine="reveal">
          {t.gets.map((g) => {
            const size = g.picture ? pictureInfo(g.picture.src) : {};
            return (
              <li key={g.title} data-cine-item>
                {g.picture ? <img src={media(g.picture.src)} alt={g.picture.alt} width={size.width} height={size.height} loading="lazy" decoding="async" /> : null}
                <p className="gain">{g.gain}</p>
                <h3>{g.title}</h3>
                <p>{g.text}</p>
              </li>
            );
          })}
        </ul>
      </section>

      <section aria-labelledby="how-h" id="how">
        <h2 id="how-h">How it works</h2>
        <figure className={how.width && how.height && how.height > how.width ? "pic tool-how tool-how-tall" : "pic tool-how"} data-cine="reveal">
          <img src={media(t.how.src)} alt={t.how.alt} width={how.width} height={how.height} loading="lazy" decoding="async" />
        </figure>
      </section>

      {t.pairs.length ? (
        <section aria-labelledby="pairs-h" id="pairs">
          <h2 id="pairs-h">Works best with</h2>
          <ul className="pairs" data-cine="reveal">
            {t.pairs.map((p) => {
              const other = getTool(p.slug);
              if (!other) return null;
              return (
                <li key={p.slug} data-cine-item>
                  <Link to={`/tools/${other.slug}`} viewTransition>
                    <Glyph slug={other.slug} className="glyph glyph-sm" />
                    <span><strong>{other.name}</strong><span>{p.text}</span></span>
                  </Link>
                </li>
              );
            })}
          </ul>
        </section>
      ) : null}

      {levels ? null : <section aria-labelledby="start-h" className="tool-start">
        <h2 id="start-h">Start here</h2>
        <div className="start-grid">
          <div className="start-card" id="try-it">
            <h3>{play ? site.labels.startPlay : site.labels.startPrompt}</h3>
            {play ? (
              <p className="actions">
                {play.map((p, i) => <SmartLink key={p.href} href={p.href} newTab={p.newTab} className={i === 0 ? "btn btn-light" : "btn btn-ghost"}>{p.label}</SmartLink>)}
              </p>
            ) : null}
            <PromptCard prompt={prompt} label={site.labels.copyPrompt} />
            <p className="start-note">{t.tryIt.check}</p>
            <p className="start-note"><span className="status-word">{t.status.label}</span> {t.tryIt.tested}</p>
          </div>
          <div className="start-card" id="details">
            <h3>{site.labels.startDetails}</h3>
            <div className="detail-cols">
              <DetailList heading={site.labels.forYou} links={d.you} />
              <DetailList heading={site.labels.forAgents} links={d.agents} />
            </div>
          </div>
        </div>

      </section>}

      <Questions items={shown} id="faq" />
      <p className="tool-status"><span className="status-word">{t.status.label}</span> {t.status.text}</p>
      {levels ? (
        <nav className="tool-foot" aria-label={site.labels.onThisPage}>
          <a href="#how">How it works</a>
          {t.tabs.some((x) => x.id === "examples") ? <a href="#examples">Worked examples</a> : null}
          {t.pairs.length ? <a href="#pairs">Works best with</a> : null}
          <a href="#faq">Questions</a>
          <a href={t.readme}>GitHub</a>
        </nav>
      ) : null}
    </div>
  );
}

/**
 * A tool page. The first screen is the promise and the tool's output, never a mood picture. A tool with
 * levels of use (its _build/site.json) then shows "Three ways to use <tool>", the Level 1 prompt beside a
 * before-and-after toggle, and a short footer of links in place of the two closing cards. Then one
 * short overview: what it is in one answer of 40 to 60 words, why it matters (the gain each part brings), how it works as a drawing, what it works best with, and two actions:
 * the prompt, and the details for a person and for their agents. Guides, examples and test notes are
 * tabs, so the page a new visitor meets stays short.
 *
 * The one piece of motion that plays by itself is the opening: the promise rises word by word, then
 * the output lights up. The output is never hidden while that happens.
 */
export function ToolPage({ t, prompt, guides, questions, levels = null }: { t: Tool; prompt: string; guides: GuideDoc[]; questions: Question[]; levels?: Levels | null }) {
  const play = t.tryIt.play;
  const items = [
    { id: "overview", label: "Overview", content: <Overview t={t} prompt={prompt} guides={guides} questions={questions} levels={levels} /> },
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
      <section className="tool-hero" aria-labelledby="tool-h">
        <div className="wrap tool-hero-grid">
          <div className="tool-hero-top">
            <p className="crumb" data-cine-after="0"><Link to="/tools" viewTransition>Tools</Link></p>
            {/* One heading holds the name and the promise: the name alone says nothing to a search engine or a screen reader. */}
            <h1 id="tool-h">
              <span className="tool-title" data-cine-after="0"><Glyph slug={t.slug} /><span>{t.name}</span></span>
              <SplitText as="span" className="tool-promise" cine="title" text={t.promise} once />
            </h1>
            <p className="tool-sub" data-cine-after="1">{t.sub}</p>
          </div>
          <div className="tool-hero-actions" data-cine-after="2">
            <div className="actions">
              {play
                ? <SmartLink href={play[0].href} newTab={play[0].newTab} className="btn btn-light">{play[0].label}</SmartLink>
                : <CopyButton text={prompt} label={site.labels.copyPrompt} />}
              {levels
                ? <a className="btn btn-ghost" href="#ways">{site.labels.seeWays}</a>
                : <a className="btn btn-ghost" href="#details">{site.labels.seeDetails}</a>}
            </div>
            <p className="status-line"><span className="status-word">{t.status.label}</span> {site.labels.worksIn}</p>
          </div>
          <Stage stage={t.stage} tool={t.name} />
        </div>
      </section>
      <Tabs key={t.slug} items={items} label={`${t.name}: overview and details`} />
    </>
  );
}
