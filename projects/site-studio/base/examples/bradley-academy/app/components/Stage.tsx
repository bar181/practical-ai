import { useEffect, useRef, useState } from "react";
import { site } from "../content/site";
import type { Shot, Stage as StageContent } from "../content/types";
import { prefersReducedMotion } from "../lib/cinema";
import { media, pageHref } from "../lib/paths";
import { pictureInfo } from "../lib/pictures";
import { Clip } from "./Clip";

/** One capture: a video when one sits beside the picture, so it can be paused; the picture otherwise. */
export function Capture({ shot, playing }: { shot: Shot; playing: boolean }) {
  const info = pictureInfo(shot.src);
  const video = useRef<HTMLVideoElement>(null);
  useEffect(() => {
    const v = video.current;
    if (!v) return;
    if (playing) v.play().catch(() => {});       // a browser may refuse to start a video; the still stays up
    else v.pause();
  }, [playing]);
  return info.video
    ? <Clip ref={video} src={shot.src} alt={shot.alt} width={info.width} height={info.height} hero />
    : <img src={media(shot.src)} alt={shot.alt} width={info.width} height={info.height} decoding="async" />;
}

function Screen({ shot, label, lit, playing }: { shot: Shot; label: string; lit?: boolean; playing: boolean }) {
  return (
    <figure className={lit ? "stage-screen stage-lit" : "stage-screen"}>
      <Capture shot={shot} playing={playing} />
      <figcaption>
        {/* With a live page, the name is the link to it: three captures side by side stay quiet. */}
        {shot.href
          ? <a className="stage-name" href={pageHref(shot.href)} aria-label={`${label}: ${site.labels.openLive.toLowerCase()}`} {...(shot.newTab ? { target: "_blank", rel: "noopener" } : {})}>{label}</a>
          : <strong>{label}</strong>}
      </figcaption>
    </figure>
  );
}

/**
 * The tool's output, on the first screen of its page. Three shapes: the same content without the
 * tool and with it, two or three phone captures side by side, or one capture in a window.
 * A capture with a video plays by itself unless the reader asked for less motion, and one button
 * pauses every one. Before the page's script runs each shows its still, and a tall capture shows whole.
 */
export function Stage({ stage, tool }: { stage: StageContent; tool: string }) {
  const [shown, setShown] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [whole, setWhole] = useState(false);
  useEffect(() => { if (!prefersReducedMotion()) setPlaying(true); }, []);

  const choices = stage.kind === "compare" ? stage.after : stage.kind === "window" ? stage.shots : [];
  const every = stage.kind === "compare" ? [stage.before, ...stage.after] : stage.shots;
  const moves = every.some((s) => pictureInfo(s.src).video);
  const current = choices[shown];
  const size = current ? pictureInfo(current.src) : {};
  // A capture much taller than it is wide shows its top first, with a button for the rest.
  const tall = stage.kind === "window" && !!size.width && !!size.height && size.height / size.width > 1.05;

  return (
    <div className={`stage stage-${stage.kind}`} id="demo">
      <div className="stage-box">
        {stage.kind === "compare" ? (
          <div className="stage-row">
            <Screen shot={stage.before} label={`Without ${tool}`} playing={playing} />
            {/* Keyed, so switching starts the new capture from its first frame. */}
            <Screen key={current.src} shot={current} label={`With ${tool}`} lit playing={playing} />
          </div>
        ) : stage.kind === "screens" ? (
          <div className="stage-row" style={{ gridTemplateColumns: `repeat(${stage.shots.length}, minmax(0, 1fr))` }}>
            {stage.shots.map((s) => <Screen key={s.src} shot={s} label={s.name} lit playing={playing} />)}
          </div>
        ) : (
          <figure className={`stage-window stage-lit${tall && !whole ? " stage-cut" : ""}`}>
            <div className="stage-view" key={current.src}><Capture shot={current} playing={playing} /></div>
            <figcaption>
              {choices.length > 1 ? null : <strong>{current.name}</strong>}
              {current.href ? <a href={pageHref(current.href)} {...(current.newTab ? { target: "_blank", rel: "noopener" } : {})}>{site.labels.openLive}</a> : null}
            </figcaption>
          </figure>
        )}
        <div className="stage-controls js-only">
          {choices.length > 1 ? (
            <div className="stage-switch" role="group" aria-label={stage.kind === "compare" ? "Choose the designed version" : "Choose what to show"}>
              {choices.map((c, i) => (
                <button key={c.name} type="button" aria-pressed={i === shown} onClick={() => { setShown(i); setWhole(false); }}>{c.name}</button>
              ))}
            </div>
          ) : null}
          {tall ? (
            <button type="button" className="stage-btn" aria-expanded={whole} onClick={() => setWhole((w) => !w)}>
              {whole ? site.labels.showLess : site.labels.showWhole}
            </button>
          ) : null}
          {moves ? (
            <button type="button" className="stage-btn stage-pause" onClick={() => setPlaying((p) => !p)}>
              {playing ? site.labels.pauseDemo : site.labels.playDemo}
            </button>
          ) : null}
        </div>
      </div>
      <p className="stage-caption">{stage.caption}</p>
    </div>
  );
}
