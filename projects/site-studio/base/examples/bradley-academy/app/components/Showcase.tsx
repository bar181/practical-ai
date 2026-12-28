import { useState } from "react";
import { brand } from "../content/brand";
import { media } from "../lib/paths";

/**
 * The research showcase: Bradley's film of AISP's second milestone, on the screen of the home page's
 * opening scene and on Research. The film is the site's own file (assets/videos/, copied to
 * media/videos/ by scripts/sync.mjs), so nothing loads from another site. Only the poster loads
 * until the reader presses play. It plays with the browser's own controls, so it works before any
 * script runs; the large play mark is decoration and leaves once the film starts.
 */
export function Showcase({ eager = false }: { eager?: boolean }) {
  const s = brand.showcase;
  const [started, setStarted] = useState(false);
  return (
    <figure className="showcase" data-cine-after="1">
      <p className="showcase-kicker">{s.kicker}</p>
      <div className="showcase-screen">
        <video
          controls
          playsInline
          preload="none"
          poster={media(`${s.file}-poster.webp`)}
          width={1280}
          height={582}
          aria-label={s.videoLabel}
          onPlay={() => setStarted(true)}
        >
          <source src={media(`${s.file}.mp4`)} type="video/mp4" />
          <track kind="captions" src={media(`${s.file}.en.vtt`)} srcLang="en" label="English" />
          <a href={s.watch.href}>{s.watch.label}</a>
        </video>
        {started ? null : <span className="showcase-button" aria-hidden="true"><svg viewBox="0 0 24 24" focusable="false"><path d="M8 5.5v13l11-6.5z" /></svg></span>}
      </div>
      {/* The poster as a picture too, so the first paint has it at once (a video poster cannot be given priority) */}
      {eager ? <link rel="preload" as="image" href={media(`${s.file}-poster.webp`)} fetchPriority="high" /> : null}
      <figcaption className="showcase-caption">
        <p className="showcase-title">{s.title}</p>
        <p className="showcase-line">{s.line}</p>
        <ul className="showcase-stats">
          {s.stats.map((x) => <li key={x.big}><strong>{x.big}</strong><span>{x.text}</span></li>)}
        </ul>
        <p className="showcase-note">{s.note}</p>
        <p className="showcase-links">
          <a href={s.watch.href} rel="noopener">{s.watch.label}</a>
          <a href={s.repo.href} rel="noopener">{s.repo.label}</a>
        </p>
      </figcaption>
    </figure>
  );
}
