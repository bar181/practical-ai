import { works } from "../content/brand";
import { SmartLink } from "./SmartLink";

type WorkId = (typeof works)[number]["id"];

/** A small drawing for each body of work: a parse tree, a tangle made straight, a recording, and a closed loop. */
function WorkArt({ id }: { id: WorkId }) {
  return (
    <svg className="work-art" viewBox="0 0 200 110" aria-hidden="true" focusable="false">
      {id === "aisp" ? (
        <>
          <path className="art-dim" d="M100 16 L150 54 M150 54 L150 94 M52 54 L28 94" />
          <path className="art-lit" d="M100 16 L52 54 L76 94" />
          <g className="art-nodes"><circle cx="150" cy="54" r="6" /><circle cx="150" cy="94" r="6" /><circle cx="28" cy="94" r="6" /></g>
          <g className="art-nodes art-nodes-lit"><circle cx="100" cy="16" r="7" /><circle cx="52" cy="54" r="7" /><circle cx="76" cy="94" r="7" /></g>
        </>
      ) : id === "acl" ? (
        <>
          <path className="art-dim" d="M16 34 C40 6 34 84 58 52 S44 18 70 40 S62 92 20 74" />
          <path className="art-dim" d="M86 55 H106 M99 47 L107 55 L99 63" />
          <path className="art-lit" d="M124 30 H184 M124 55 H172 M124 80 H180" />
        </>
      ) : id === "bar" ? (
        <>
          <path className="art-dim" d="M16 78 H184" />
          <path className="art-lit" d="M30 78 V52 M54 78 V34 M78 78 V60 M102 78 V26 M126 78 V46" />
          <path className="art-dim" d="M150 78 V58" />
          <g className="art-nodes art-nodes-lit"><circle cx="174" cy="78" r="8" /></g>
          <circle className="art-dot" cx="174" cy="78" r="3.5" />
        </>
      ) : (
        <>
          <path className="art-dim" d="M100 14 a41 41 0 1 1 -29 12" />
          <path className="art-dim" d="M60 14 L71 26 L56 30" />
          <rect className="art-lock" x="84" y="50" width="32" height="26" rx="5" />
          <path className="art-lit" d="M90 50 v-8 a10 10 0 0 1 20 0 v8" />
        </>
      )}
    </svg>
  );
}

/**
 * The research in brief: each body of work in two or three lines, with whether it is open to view.
 * `contactHref` is where "Contact me" goes: a place on this page, or the Research page from elsewhere.
 * `compact` leaves out what is public in each, for the home page; Research shows it in full.
 */
export function Works({ contactHref = "/research#contact", compact = false }: { contactHref?: string; compact?: boolean }) {
  return (
    <ul className="works" data-cine="reveal">
      {works.map((w) => (
        <li key={w.id} className={w.open ? "work" : "work work-closed"} data-cine-item>
          <WorkArt id={w.id} />
          <p className="work-status"><span className={w.open ? "status-word" : "status-word status-closed"}>{w.status}</span></p>
          <h3>{w.name}</h3>
          <p className="work-line">{w.line}</p>
          {compact ? null : <p className="work-proof">{w.proof}</p>}
          <p className="work-link">
            {w.open ? <SmartLink href={w.link.href}>{w.link.label}</SmartLink> : <SmartLink href={contactHref}>{w.link.label}</SmartLink>}
          </p>
        </li>
      ))}
    </ul>
  );
}
