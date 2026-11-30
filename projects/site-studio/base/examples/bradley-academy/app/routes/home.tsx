import { Link } from "react-router";
import type { Route } from "./+types/home";
import { brand, contact } from "../content/brand";
import { Lattice } from "../components/Art";
import { SceneImage } from "../components/Scene";
import { SmartLink } from "../components/SmartLink";
import { SplitText } from "../components/SplitText";
import { Works } from "../components/Works";
import { FeaturedBand } from "../components/Featured";
import { faqJsonLd, pageMeta, personJsonLd } from "../lib/meta";
import { Questions, asQuestions } from "../components/Questions";
import { media } from "../lib/paths";
import { site } from "../content/site";
import { getTool } from "../content/tools";

const faq = asQuestions(brand.faq);

export const meta: Route.MetaFunction = () => [...pageMeta(brand.metaTitle, brand.metaDescription, "/"), personJsonLd, ...faqJsonLd(faq)];

/** The picture on each door: a drawing for research, Bradley's photograph for the architect, three tool outputs for the tools. */
function DoorArt({ id }: { id: string }) {
  if (id === "research") return <div className="door-art door-art-research"><Lattice /></div>;
  if (id === "tools") {
    return (
      <div className="door-art door-art-tools">
        {brand.doors.toolCards.map((slug) => <img key={slug} src={media(`${slug}/card.webp`)} alt="" width={640} height={480} loading="lazy" decoding="async" />)}
      </div>
    );
  }
  return (
    <div className="door-art door-art-architect">
      <img src={media(site.labels.authorPhoto)} alt="" width={180} height={180} loading="lazy" decoding="async" />
    </div>
  );
}

/**
 * Bradley's home page: a short profile for a business reader. Who he is, what he does as three doors
 * (AI research, agentic architecture, and the tools as proof), the research in two or three lines for
 * each body of work, his roles, and one way to get in touch.
 */
export default function Home() {
  return (
    <>
      {/* Opening scene: Bradley, and what he does */}
      <section className="hero hero-brand" aria-labelledby="hero-h">
        <SceneImage id="home-hero" cine="kenburns" eager className="hero-img" />
        <div className="hero-shade" aria-hidden="true" />
        <div className="letterbox top" data-letterbox aria-hidden="true" />
        <div className="letterbox bottom" data-letterbox aria-hidden="true" />
        <div className="wrap hero-inner">
          <p className="hero-kicker hero-id" data-cine-after="0">
            <img src={media(site.labels.authorPhoto)} alt="" width={56} height={56} className="hero-face" />
            <span>{brand.hero.kicker}</span>
          </p>
          <SplitText as="h1" id="hero-h" className="hero-title hero-name" cine="title" text={brand.hero.title} />
          <p className="hero-lead" data-cine-after="1">{brand.hero.lead}</p>
          <div className="actions" data-cine-after="2">
            {brand.hero.actions.map((a, i) => (
              <SmartLink key={a.href} href={a.href} className={i === 0 ? "btn btn-light" : i === 1 ? "btn btn-ghost" : "btn-text"}>{a.label}</SmartLink>
            ))}
          </div>
          {/* What the tools make, on the first screen: real outputs, each one tap from its page */}
          <ul className="hero-outputs" aria-label="What the tools make" data-cine-after="3">
            {brand.doors.toolCards.map((slug) => {
              const t = getTool(slug);
              return t ? (
                <li key={slug}>
                  <Link to={`/tools/${slug}`} viewTransition>
                    <img src={media(`${slug}/card.webp`)} alt="" width={640} height={480} decoding="async" />
                    <span>{t.name}</span>
                  </Link>
                </li>
              ) : null;
            })}
          </ul>
        </div>
      </section>

      {/* The record, one line */}
      <section className="proof" aria-label="The record">
        <ul className="wrap proof-list" data-cine="reveal">
          {brand.proof.map((p) => (
            <li key={p.strong} data-cine-item><strong>{p.strong}</strong><span>{p.rest}</span></li>
          ))}
        </ul>
      </section>

      {/* The featured explainer, one click from its own page */}
      <FeaturedBand />

      {/* Three doors, each with a picture of what is behind it */}
      <section className="doors-section" aria-labelledby="doors-h">
        <div className="wrap">
          <h2 id="doors-h" className="results-h" data-cine="reveal">{brand.doors.heading}</h2>
          <ul className="doors" data-cine="reveal">
            {brand.doors.items.map((d) => (
              <li key={d.id} data-cine-item>
                <SmartLink href={d.link.href} className="door">
                  <DoorArt id={d.id} />
                  <strong>{d.title}</strong>
                  <span>{d.text}</span>
                  <span className="door-go">{d.link.label}</span>
                </SmartLink>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* The research, in two or three lines for each body of work */}
      <section className="works-section" aria-labelledby="works-h">
        <div className="wrap">
          <h2 id="works-h" className="results-h" data-cine="reveal">{brand.research.heading}</h2>
          <div className="works-lead statement-short" data-cine="words" data-short><SplitText className="statement-text statement-lead" text={brand.statement} /></div>
          <Works compact />
        </div>
      </section>

      {/* Roles */}
      <section className="network" aria-labelledby="network-h">
        <div className="wrap">
          <h2 id="network-h" className="network-h" data-cine="reveal">{brand.network.heading}</h2>
          <ul className="roles" data-cine="reveal">
            {brand.network.items.map((n) => (
              <li key={n.org} data-cine-item>
                <p className="role-org">{n.org}</p>
                <p className="role-name">{n.role}</p>
                <p className="role-text">{n.text}{"link" in n && n.link ? <> <SmartLink href={n.link.href}>{n.link.label}</SmartLink></> : null}</p>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* Questions, each answered first */}
      <section className="page-faq" aria-label="Questions">
        <div className="wrap"><Questions items={faq} id="home-faq" /></div>
      </section>

      {/* For research partners */}
      <section className="take take-scene early" aria-labelledby="early-h">
        <SceneImage id="work-hero" cine="parallax" className="take-img" />
        <div className="wrap narrow" data-cine="reveal">
          <h2 id="early-h" data-cine-item>{brand.earlyAccess.heading}</h2>
          <p className="reel-lead" data-cine-item>{brand.earlyAccess.text}</p>
          <p className="actions" data-cine-item><a className="btn btn-light" href={contact.linkedin.href} rel="noopener">{contact.linkedin.label}</a></p>
          <p className="early-note" data-cine-item>{contact.note}</p>
        </div>
      </section>
    </>
  );
}
