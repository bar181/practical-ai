import { useState } from "react";
import { brand } from "../content/brand";
import { media } from "../lib/paths";

/**
 * The research showcase: Bradley's video on the screen of the home page's opening scene.
 * Nothing loads from YouTube until the reader presses play: the picture is the site's own, and the
 * player (YouTube's no-cookie address) replaces it on the press. Before any script runs, and for
 * agents, the picture is a plain link to the video.
 */
export function Showcase() {
  const s = brand.showcase;
  const [playing, setPlaying] = useState(false);
  return (
    <figure className="showcase" data-cine-after="1">
      <p className="showcase-kicker">{s.kicker}</p>
      <div className="showcase-screen">
        {playing ? (
          <iframe
            src={`https://www.youtube-nocookie.com/embed/${s.videoId}?autoplay=1&rel=0`}
            title={s.title}
            allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
            referrerPolicy="strict-origin-when-cross-origin"
            allowFullScreen
          />
        ) : (
          <a className="showcase-play" href={s.watch.href} rel="noopener" onClick={(e) => { e.preventDefault(); setPlaying(true); }}>
            <img
              src={media(`${s.poster}.webp`)}
              srcSet={`${media(`${s.poster}-640.webp`)} 640w, ${media(`${s.poster}.webp`)} 1280w`}
              sizes="(min-width: 980px) 46vw, 100vw"
              alt={s.posterAlt}
              width={1280}
              height={720}
              fetchPriority="high"
              decoding="async"
            />
            <span className="showcase-button" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false"><path d="M8 5.5v13l11-6.5z" /></svg></span>
            <span className="sr-only">{s.playLabel}</span>
          </a>
        )}
      </div>
      <figcaption className="showcase-caption">
        <p className="showcase-title">{s.title}</p>
        <p className="showcase-line">{s.line}</p>
        <p className="showcase-links">
          <a href={s.watch.href} rel="noopener">{s.watch.label}</a>
          <a href={s.repo.href} rel="noopener">{s.repo.label}</a>
        </p>
      </figcaption>
    </figure>
  );
}
