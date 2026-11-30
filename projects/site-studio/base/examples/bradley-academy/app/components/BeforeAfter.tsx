import { useEffect, useRef, useState } from "react";
import { site } from "../content/site";
import type { Shot } from "../content/types";
import { prefersReducedMotion } from "../lib/cinema";
import { Capture } from "./Stage";

type Side = "before" | "after";

/**
 * Level 1's demonstration: one artifact before and after the tool, in one frame with a toggle.
 * It opens on Before, then turns to After once by itself when it comes into view, unless the reader
 * asked for less motion or has already chosen. Before the page's script runs, both show side by side.
 */
export function BeforeAfter({ before, after, caption, tool }: { before: Shot; after: Shot; caption: string; tool: string }) {
  const [side, setSide] = useState<Side>("after");
  const [live, setLive] = useState(false);
  const chosen = useRef(false);
  const box = useRef<HTMLDivElement>(null);

  useEffect(() => {
    setLive(true);
    if (prefersReducedMotion()) return;
    setSide("before");
    const el = box.current;
    if (!el || !("IntersectionObserver" in window)) return;
    let timer = 0;
    const seen = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      seen.disconnect();
      timer = window.setTimeout(() => { if (!chosen.current) setSide("after"); }, 1800);
    }, { threshold: 0.6 });
    seen.observe(el);
    return () => { seen.disconnect(); window.clearTimeout(timer); };
  }, []);

  const choose = (s: Side) => { chosen.current = true; setSide(s); };
  const pane = (s: Side, shot: Shot) => (
    <figure className={`ba-pane ba-${s}`} aria-hidden={live && side !== s ? true : undefined}>
      {/* Keyed by side and state, so a capture starts from its first frame each time it is shown. */}
      <Capture key={`${s}-${side === s}`} shot={shot} playing={!live || side === s} />
      <figcaption>{s === "before" ? site.labels.before : `${site.labels.after}, with ${tool}`}</figcaption>
    </figure>
  );
  return (
    <div className={live ? "ba ba-live" : "ba"} data-side={side} ref={box}>
      <div className="ba-frame">
        {pane("before", before)}
        {pane("after", after)}
      </div>
      <div className="ba-switch js-only" role="group" aria-label={`The artifact before and after ${tool}`}>
        <button type="button" aria-pressed={side === "before"} onClick={() => choose("before")}>{site.labels.before}</button>
        <button type="button" aria-pressed={side === "after"} onClick={() => choose("after")}>{site.labels.after}</button>
      </div>
      <p className="stage-caption">{caption}</p>
    </div>
  );
}
