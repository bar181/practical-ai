import type { ElementType } from "react";

/**
 * Text that the motion layer can animate word by word. Screen readers and search engines read the
 * whole sentence from a hidden copy; the animated words are hidden from them. React owns every
 * span, so nothing is rewritten behind its back.
 */
export function SplitText({ text, as: Tag = "p", className, cine, id, once }: { text: string; as?: ElementType; className?: string; cine?: string; id?: string; once?: boolean }) {
  const parts = text.split(/(\s+)/);
  const words = parts.map((p, i) => (p.trim() ? <span key={i} className="w"><span>{p}</span></span> : p));
  // `once`: inside a heading the words appear one time only, read as they are, so a search engine
  // does not find the page's main heading written twice.
  if (once) return <Tag className={className} data-cine={cine} id={id}>{words}</Tag>;
  return (
    <Tag className={className} data-cine={cine} id={id}>
      <span className="sr-only">{text}</span>
      <span aria-hidden="true">{words}</span>
    </Tag>
  );
}
