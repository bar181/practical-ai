import type { GuideBlock, GuideDoc, Inline } from "../content/types";
import { media } from "../lib/paths";
import { Clip } from "./Clip";
import { CopyButton } from "./CopyButton";
import { SmartLink } from "./SmartLink";

export function Line({ c }: { c: Inline[] }) {
  return (
    <>
      {c.map((n, i) => {
        switch (n.t) {
          case "text": return n.v;
          case "code": return <code key={i}>{n.v}</code>;
          case "strong": return <strong key={i}><Line c={n.c} /></strong>;
          case "em": return <em key={i}><Line c={n.c} /></em>;
          case "link": return <SmartLink key={i} href={n.href}><Line c={n.c} /></SmartLink>;
        }
      })}
    </>
  );
}

/** The plain words of a line, for a label. */
const words = (c: Inline[]): string => c.map((n) => ("v" in n ? n.v : words(n.c))).join("");

// What a code block is, from its language in the guide. One with no language is a prompt.
const kinds: Record<string, { bar: string; copy: string }> = {
  "": { bar: "Prompt: paste it into your chatbot or agent", copy: "Copy the prompt" },
  sh: { bar: "Terminal", copy: "Copy the commands" },
  "claude-code": { bar: "In Claude Code", copy: "Copy the commands" },
  json: { bar: "Settings file", copy: "Copy the settings" },
  text: { bar: "Format", copy: "Copy" },
};

function Block({ b }: { b: GuideBlock }) {
  switch (b.t) {
    case "h":
      return b.level === 2 ? <h3 id={b.id} className="guide-h"><Line c={b.c} /></h3> : <h4 id={b.id}><Line c={b.c} /></h4>;
    case "p":
      return <p><Line c={b.c} /></p>;
    case "ul":
      return <ul className="guide-list">{b.items.map((it, i) => <li key={i}><Line c={it} /></li>)}</ul>;
    case "ol":
      return <ol className="guide-steps-list">{b.items.map((it, i) => <li key={i}><Line c={it} /></li>)}</ol>;
    case "code": {
      const kind = kinds[b.lang] ?? { bar: b.lang, copy: "Copy" };
      return (
        <figure className="prompt guide-code">
          <figcaption className="prompt-bar"><span>{kind.bar}</span></figcaption>
          <div className="prompt-actions"><CopyButton text={b.v} label={kind.copy} next={b.lang === ""} /></div>
          <pre tabIndex={0}><code>{b.v}</code></pre>
        </figure>
      );
    }
    case "pics":
      return (
        <div className="guide-pics">
          {/* A capture taller than it is wide is a phone screen: two sit side by side, even on a phone. */}
          {b.pics.map((p) => {
            const shape = p.width && p.height && p.height > p.width ? "pic-tall" : "pic-wide";
            return p.video
              ? <Clip key={p.src} src={p.src} alt={p.alt} width={p.width} height={p.height} className={shape} />
              : <img key={p.src} src={media(p.src)} alt={p.alt} width={p.width} height={p.height} loading="lazy" decoding="async" className={shape} />;
          })}
        </div>
      );
    case "table":
      return (
        <div className="table-wrap" tabIndex={0} role="region" aria-label={`Table: ${b.head.map(words).join(", ")}`}>
          <table>
            <thead><tr>{b.head.map((h, i) => <th key={i} scope="col"><Line c={h} /></th>)}</tr></thead>
            <tbody>
              {b.rows.map((r, j) => (
                <tr key={j}>
                  {r.map((c, k) => k === 0
                    ? <th key={k} scope="row"><Line c={c} /></th>
                    : <td key={k} data-label={words(b.head[k])}><Line c={c} /></td>)}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      );
  }
}

/** A guide from the project's guides/ folder, drawn as one tab of the tool page. */
export function Guide({ doc }: { doc: GuideDoc }) {
  return (
    <article className="wrap guide-doc">
      <h2>{doc.title}</h2>
      {doc.lead ? <p className="section-lead"><Line c={doc.lead} /></p> : null}
      {doc.blocks.map((b, i) => <Block key={i} b={b} />)}
    </article>
  );
}
