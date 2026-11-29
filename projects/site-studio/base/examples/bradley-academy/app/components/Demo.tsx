import { useEffect, useRef, useState } from "react";
import { site } from "../content/site";
import type { DemoScreen, Simple } from "../content/types";
import { prefersReducedMotion } from "../lib/cinema";
import { media, pageHref } from "../lib/paths";
import { Clip } from "./Clip";

function Screen({ s, lit, playing }: { s: DemoScreen; lit?: boolean; playing: boolean }) {
  const video = useRef<HTMLVideoElement>(null);
  useEffect(() => {
    const v = video.current;
    if (!v) return;
    if (playing) v.play().catch(() => {});       // a browser may refuse to start a video; the still stays up
    else v.pause();
  }, [playing]);
  return (
    <figure className={lit ? "demo-screen demo-lit" : "demo-screen"}>
      {s.video
        ? <Clip ref={video} src={s.src} alt={s.alt} hero />
        : <img src={media(s.src)} alt={s.alt} width={390} height={760} decoding="async" />}
      <figcaption>
        <strong>{s.label}</strong>
        {s.href ? <a href={pageHref(s.href)}>Open the live page</a> : null}
      </figcaption>
    </figure>
  );
}

/**
 * The tool's result, on the first screen: the same content without the tool and with it, as two
 * captures of real pages. With more than one "after", a switch chooses which to show.
 * The captures play by themselves unless the reader asked for less motion, and one button pauses
 * both. Before the page's script runs each shows its still, so the demo makes its point without script.
 */
export function Demo({ demo }: { demo: Simple["demo"] }) {
  const [shown, setShown] = useState(0);
  const [playing, setPlaying] = useState(false);
  useEffect(() => { if (!prefersReducedMotion()) setPlaying(true); }, []);
  const moves = demo.before.video || demo.after.some((a) => a.video);
  return (
    <div className="demo" id="demo">
      <div className="demo-box">
        <div className="demo-screens">
          <Screen s={demo.before} playing={playing} />
          {/* Keyed, so switching starts the new capture from its first frame. */}
          <Screen key={demo.after[shown].src} s={demo.after[shown]} lit playing={playing} />
        </div>
        <div className="demo-controls js-only">
          {demo.after.length > 1 ? (
            <div className="demo-switch" role="group" aria-label="Choose the designed version">
              {demo.after.map((a, i) => (
                <button key={a.name} type="button" aria-pressed={i === shown} onClick={() => setShown(i)}>{a.name}</button>
              ))}
            </div>
          ) : null}
          {moves ? (
            <button type="button" className="demo-pause" onClick={() => setPlaying((p) => !p)}>
              {playing ? site.labels.pauseDemo : site.labels.playDemo}
            </button>
          ) : null}
        </div>
      </div>
      <p className="demo-caption">{demo.caption}</p>
    </div>
  );
}
