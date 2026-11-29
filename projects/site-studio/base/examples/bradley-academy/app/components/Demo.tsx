import { useEffect, useRef, useState } from "react";
import type { DemoScreen, Simple } from "../content/types";
import { prefersReducedMotion } from "../lib/cinema";
import { media, pageHref } from "../lib/paths";
import { freezeAnimatedImages } from "../lib/still";

function Screen({ s, lit, eager }: { s: DemoScreen; lit?: boolean; eager?: boolean }) {
  return (
    <figure className={lit ? "demo-screen demo-lit" : "demo-screen"}>
      <img src={media(s.src)} alt={s.alt} width={390} height={760} loading={eager ? "eager" : "lazy"} decoding="async" />
      <figcaption>
        <strong>{s.label}</strong>
        {s.href ? <a href={pageHref(s.href)}>Open the live page</a> : null}
      </figcaption>
    </figure>
  );
}

/**
 * The tool's result, on the first screen: the same content without the tool and with it, as two
 * captures that play by themselves. With more than one "after", a switch chooses which to show.
 * Before the page's script runs the first "after" shows, so the demo needs no script to make its point.
 */
export function Demo({ demo }: { demo: Simple["demo"] }) {
  const [shown, setShown] = useState(0);
  const box = useRef<HTMLDivElement>(null);
  // The page stills its animated captures once, when it opens, for a reader who asked for less motion.
  // Each press of the switch brings in a fresh capture after that, so still it too. Stilling twice is safe.
  useEffect(() => {
    if (!box.current || !prefersReducedMotion()) return;
    return freezeAnimatedImages(box.current);
  }, [shown]);
  return (
    <div className="demo" id="demo">
      <div className="demo-box" ref={box}>
        <div className="demo-screens">
          <Screen s={demo.before} eager />
          {/* Keyed, so switching starts the new capture from its first frame. */}
          <Screen key={demo.after[shown].src} s={demo.after[shown]} lit eager={shown === 0} />
        </div>
        {demo.after.length > 1 ? (
          <div className="demo-switch js-only" role="group" aria-label="Choose the designed version">
            {demo.after.map((a, i) => (
              <button key={a.name} type="button" aria-pressed={i === shown} onClick={() => setShown(i)}>{a.name}</button>
            ))}
          </div>
        ) : null}
      </div>
      <p className="demo-caption">{demo.caption}</p>
    </div>
  );
}
