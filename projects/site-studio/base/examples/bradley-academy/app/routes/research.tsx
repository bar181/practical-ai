import type { Route } from "./+types/research";
import { brand, contact, research } from "../content/brand";
import { Lattice } from "../components/Art";
import { Showcase } from "../components/Showcase";
import { SmartLink } from "../components/SmartLink";
import { SplitText } from "../components/SplitText";
import { Works } from "../components/Works";
import { faqJsonLd, pageMeta } from "../lib/meta";
import { Questions, asQuestions } from "../components/Questions";

const faq = asQuestions(research.faq);

export const meta: Route.MetaFunction = () => [...pageMeta(research.metaTitle, research.metaDescription, "/research/"), ...faqJsonLd(faq)];

/**
 * Research, for a business reader deciding how advanced the work is. Short on purpose: the work in
 * two or three lines each and whether it is open, what the work shows, the background, and one way
 * to ask about the closed research. Each figure is stated exactly as its public source states it.
 */
export default function Research() {
  const { hero } = research;
  return (
    <>
      <section className="hero hero-page hero-lattice" aria-labelledby="research-h">
        <Lattice />
        <div className="hero-shade" aria-hidden="true" />
        <div className="wrap hero-inner">
          <p className="hero-kicker" data-cine-after="0">{hero.kicker}</p>
          <SplitText as="h1" id="research-h" className="hero-title hero-title-page" cine="title" text={hero.title} />
          <p className="hero-lead" data-cine-after="1">{hero.lead}</p>
          <div className="actions" data-cine-after="2">
            <a className="btn btn-light" href="#work">{hero.actions.open}</a>
            <a className="btn btn-ghost" href="#contact">{hero.actions.contact}</a>
          </div>
        </div>
      </section>

      <section className="works-section" id="work" aria-labelledby="works-h">
        <div className="wrap">
          <h2 id="works-h" className="results-h" data-cine="reveal">{research.works.heading}</h2>
          <Works contactHref="#contact" />
        </div>
      </section>

      {/* The film of the second milestone */}
      <section className="showcase-section" aria-labelledby="film-h">
        <div className="wrap">
          <h2 id="film-h" className="results-h" data-cine="reveal">{brand.showcaseHeading}</h2>
          <Showcase />
        </div>
      </section>

      <section className="results" aria-labelledby="shows-h">
        <div className="wrap">
          <h2 id="shows-h" className="results-h" data-cine="reveal">{research.shows.heading}</h2>
          <ul className="shows" data-cine="reveal">
            {research.shows.items.map((s) => (
              <li key={s.big} data-cine-item>
                <p className="result-big">{s.big}</p>
                <p className="result-from">{s.from}</p>
                <p className="result-text">{s.text}</p>
                <p className="result-source"><SmartLink href={s.href} aria-label={`The source for ${s.big}`}>The source</SmartLink></p>
              </li>
            ))}
          </ul>
        </div>
      </section>

      <section className="proof" aria-label={research.background.label}>
        <ul className="wrap proof-list" data-cine="reveal">
          {research.background.items.map((p) => (
            <li key={p.strong} data-cine-item><strong>{p.strong}</strong><span>{p.rest}</span></li>
          ))}
        </ul>
      </section>

      <section className="page-faq" aria-label="Questions">
        <div className="wrap"><Questions items={faq} id="research-faq" /></div>
      </section>

      <section className="take early" id="contact" aria-labelledby="contact-h">
        <div className="wrap narrow" data-cine="reveal">
          <h2 id="contact-h" data-cine-item>{research.contact.heading}</h2>
          <p className="reel-lead" data-cine-item>{research.contact.text}</p>
          <p className="actions" data-cine-item><a className="btn btn-light" href={contact.linkedin.href} rel="noopener">{contact.linkedin.label}</a></p>
          <p className="early-note" data-cine-item>{contact.note}</p>
        </div>
      </section>
    </>
  );
}
