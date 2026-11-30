import { CopyButton } from "./CopyButton";

/** A prompt to paste into a chatbot: one copy button first, then the words, open. */
export function PromptCard({ prompt, label, id }: { prompt: string; label: string; id?: string }) {
  return (
    <figure className="prompt" id={id}>
      <figcaption className="prompt-bar">
        <span>Paste into Claude, ChatGPT or Gemini</span>
      </figcaption>
      <div className="prompt-actions">
        <CopyButton text={prompt} label={label} />
      </div>
      {/* Always open: a visitor sees what they copy. A long prompt scrolls inside its box. */}
      <pre tabIndex={0} aria-label="The prompt"><code>{prompt}</code></pre>
    </figure>
  );
}
