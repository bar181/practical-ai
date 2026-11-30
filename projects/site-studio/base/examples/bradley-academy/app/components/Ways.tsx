import { site } from "../content/site";
import type { Level } from "../content/types";
import { SmartLink } from "./SmartLink";

type Link = { href: string; label: string };

/** The three level marks, the same on every tool: a spark for now, a case for work, linked nodes for systems. */
function LevelIcon({ n }: { n: string }) {
  const paths: Record<string, string> = {
    "1": "M13 2 4 14h7l-1 8 9-12h-7l1-8z",
    "2": "M3 8h18v12H3zM9 8V5h6v3M3 13h18",
    "3": "M4 4h6v6H4zM14 14h6v6h-6zM10 7h4a3 3 0 0 1 3 3v4",
  };
  return (
    <svg className={`way-icon way-icon-${n}`} viewBox="0 0 24 24" width="28" height="28" aria-hidden="true">
      <path d={paths[n]} fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinejoin="round" strokeLinecap="round" />
    </svg>
  );
}

/**
 * "Three ways to use <tool>": one card per level, in the order and with the names every tool uses.
 * The words are the project's own, from its _build/site.json. Level 1 leads to the prompt on this page,
 * Levels 2 and 3 to their guides' tabs; Level 3 also names the files an agent reads.
 */
export function Ways({ name, levels, agents }: { name: string; levels: Level[]; agents: Link[] }) {
  return (
    <section aria-labelledby="ways-h" className="ways" id="ways">
      <h2 id="ways-h">{site.labels.waysTo} {name}</h2>
      <ol className="way-cards" data-cine="reveal">
        {levels.map((lv) => (
          <li key={lv.n} className={lv.applies ? `way way-${lv.n}` : `way way-${lv.n} way-off`} data-cine-item>
            <p className="way-level"><LevelIcon n={lv.n} /><span>Level {lv.n} · {site.labels.levelNames[lv.n]}</span></p>
            {lv.applies ? (
              <>
                <h3>{lv.headline}</h3>
                <p>{lv.line}</p>
                <p className="way-for"><strong>For:</strong> {lv.audience}{lv.configuration === "none" ? `. ${site.labels.noSetup}.` : null}</p>
                <SmartLink className={lv.n === "1" ? "btn btn-light way-cta" : "btn btn-ghost way-cta"} href={lv.n === "1" ? "#try-it" : `#${lv.tab ?? "overview"}`}>{lv.cta}</SmartLink>
                {lv.n === "3" && agents.length ? (
                  <p className="way-agents">{site.labels.forAgents}: {agents.map((a, i) => <span key={a.href}>{i ? " · " : ""}<SmartLink href={a.href}>{a.label}</SmartLink></span>)}</p>
                ) : null}
              </>
            ) : (
              <p>{lv.reason}</p>
            )}
          </li>
        ))}
      </ol>
    </section>
  );
}
