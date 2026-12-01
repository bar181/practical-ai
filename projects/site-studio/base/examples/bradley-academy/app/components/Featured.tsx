import { useState } from "react";
import { Link } from "react-router";
import { featured } from "../content/site";
import { media, pageHref } from "../lib/paths";

/**
 * The explainer as a screen: its poster and one play control. Pressed, the live explainer takes the
 * poster's place. Before any script runs, the screen is a plain link that opens the explainer itself.
 */
export function Screen({ live = true }: { live?: boolean }) {
  const [on, setOn] = useState(false);
  const href = pageHref(featured.explainer) + featured.start;
  if (on) {
    return (
      <div className="screen screen-on">
        <iframe src={href} title={featured.frameTitle} allow="fullscreen" />
      </div>
    );
  }
  const poster = (
    <>
      <img src={media(featured.poster)} alt="" width={1252} height={705} decoding="async" />
      <span className="screen-play" aria-hidden="true"><span className="screen-dot" />{featured.play}</span>
    </>
  );
  // On its own page the screen plays here; elsewhere it goes to that page.
  return live ? (
    <a className="screen" href={href} onClick={(e) => { e.preventDefault(); setOn(true); }} aria-label={`${featured.play}: ${featured.frameTitle}`}>
      {poster}
    </a>
  ) : (
    <Link className="screen" to={featured.path} viewTransition aria-label={`${featured.play}: ${featured.frameTitle}`}>
      {poster}
    </Link>
  );
}

/** The featured explainer as a band: the screen, the hook and two actions. Home and the tools page show it. */
export function FeaturedBand() {
  return (
    <section className="featured" aria-labelledby="featured-h">
      <div className="wrap featured-grid" data-cine="reveal">
        <div data-cine-item><Screen live={false} /></div>
        <div className="featured-copy" data-cine-item>
          <p className="hero-kicker">{featured.kicker}</p>
          <h2 id="featured-h" className="featured-hook">{featured.hook}</h2>
          <p className="featured-lead">{featured.lead}</p>
          <div className="actions">
            <Link className="btn btn-light" to={featured.path} viewTransition>{featured.play}</Link>
            <Link className="btn btn-ghost" to={`${featured.path}#build`} viewTransition>{featured.build}</Link>
          </div>
        </div>
      </div>
    </section>
  );
}
