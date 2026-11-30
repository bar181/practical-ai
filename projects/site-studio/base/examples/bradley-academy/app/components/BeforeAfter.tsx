import { useEffect, useRef, useState } from "react";
import { site } from "../content/site";
import type { Demo } from "../content/types";
import { prefersReducedMotion } from "../lib/cinema";
import { pageHref } from "../lib/paths";
import { Capture } from "./Stage";

type Side = "before" | "after";

/**
 * Level 1's demonstration: real artifacts before and after the tool, from recorded runs, in one
 * frame. One switch picks the artifact; a second toggles before and after. Each artifact opens on
 * Before and turns to After by itself once, unless the reader asked for less motion or has chosen.
 * Before the page's script runs, the first artifact shows before and after side by side.
 */
export function BeforeAfter({ demos, tool, page }: { demos: Demo[]; tool: string; page?: string }) {
  const [which, setWhich] = useState(0);
  const [side, setSide] = useState<Side>("after");
  const [live, setLive] = useState(false);
  const chosen = useRef(false);
  const timer = useRef(0);
  const box = useRef<HTMLDivElement>(null);

  const turnSoon = (ms: number) => {
    window.clearTimeout(timer.current);
    timer.current = window.setTimeout(() => { if (!chosen.current) setSide("after"); }, ms);
  };

  useEffect(() => {
    setLive(true);
    if (prefersReducedMotion()) return;
    setSide("before");
    const el = box.current;
    if (!el || !("IntersectionObserver" in window)) return;
    const seen = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      seen.disconnect();
      turnSoon(1800);
    }, { threshold: 0.6 });
    seen.observe(el);
    return () => { seen.disconnect(); window.clearTimeout(timer.current); };
  }, []);

  const pick = (i: number) => {
    setWhich(i);
    chosen.current = false;
    if (prefersReducedMotion()) { setSide("after"); return; }
    setSide("before");
    turnSoon(1400);
  };
  const choose = (s: Side) => { chosen.current = true; window.clearTimeout(timer.current); setSide(s); };
  const d = demos[which];
  const pane = (s: Side) => (
    <figure className={`ba-pane ba-${s}`} aria-hidden={live && side !== s ? true : undefined}>
      {/* Keyed by artifact, side and state, so a capture starts from its first frame each time it is shown. */}
      <Capture key={`${which}-${s}-${side === s}`} shot={d[s]} playing={!live || side === s} />
      <figcaption>{s === "before" ? site.labels.before : `${site.labels.after}, with ${tool}`}</figcaption>
    </figure>
  );
  return (
    <div className={live ? "ba ba-live" : "ba"} data-side={side} ref={box}>
      {demos.length > 1 ? (
        <div className="ba-pick js-only" role="group" aria-label="Choose the artifact">
          {demos.map((x, i) => <button key={x.name} type="button" aria-pressed={i === which} onClick={() => pick(i)}>{x.name}</button>)}
        </div>
      ) : null}
      <div className="ba-frame">
        {pane("before")}
        {pane("after")}
      </div>
      <div className="ba-switch js-only" role="group" aria-label={`${d.name}: before and after ${tool}`}>
        <button type="button" aria-pressed={side === "before"} onClick={() => choose("before")}>{site.labels.before}</button>
        <button type="button" aria-pressed={side === "after"} onClick={() => choose("after")}>{site.labels.after}</button>
      </div>
      <p className="stage-caption">
        {d.caption}{" "}
        {d.href ? <a href={pageHref(d.href)}>{site.labels.openLive}</a> : null}
        {page ? <> · <a href={pageHref(page)}>{site.labels.tryDemos}</a></> : null}
      </p>
    </div>
  );
}
