import type { Question } from "../content/types";
import { Line } from "./Guide";

/**
 * Questions, each a heading a search engine or an AI assistant can find, with the answer first.
 * The first `open` answers show; the rest fold, and every answer is in the page's HTML.
 */
export function Questions({ items, heading = "Questions", id = "questions", open = 0 }: { items: Question[]; heading?: string; id?: string; open?: number }) {
  if (!items.length) return null;
  return (
    <section aria-labelledby={`${id}-h`} className="questions">
      <h2 id={`${id}-h`}>{heading}</h2>
      <div className="faq">
        {items.map((f, i) => (
          <details key={f.q} open={i < open}>
            <summary><h3>{f.q}</h3></summary>
            {f.a.map((b, k) =>
              b.t === "p" ? <p key={k}><Line c={b.c} /></p>
                : b.t === "ul" || b.t === "ol"
                  ? (b.t === "ul" ? <ul key={k}>{b.items.map((x, j) => <li key={j}><Line c={x} /></li>)}</ul> : <ol key={k}>{b.items.map((x, j) => <li key={j}><Line c={x} /></li>)}</ol>)
                  : b.t === "code" ? <pre key={k}><code>{b.v}</code></pre> : null,
            )}
          </details>
        ))}
      </div>
    </section>
  );
}

/** Plain questions written in the page's content file, as Question items. */
export const asQuestions = (list: { q: string; a: string }[]): Question[] =>
  list.map((x) => ({ q: x.q, a: [{ t: "p", c: [{ t: "text", v: x.a }] }], text: x.a }));
