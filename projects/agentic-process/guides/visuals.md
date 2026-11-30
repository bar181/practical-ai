# Agentic Process: visuals for a README and a gist

> What you can show in a README and in a gist on GitHub, what GitHub documents for each, and a working example of each one below.

A README on GitHub runs no scripts, so every visual is either a picture or something GitHub draws
for you from text. This guide lists both, says where GitHub documents each one, and shows each one
working. Open it on GitHub to see them drawn.

**How to read the table.** "Documented" means GitHub's documentation says it works there, with the
source linked. "Not documented" means the pages checked on 30 November 2026 do not say, so preview
it before you rely on it: in a gist, use a secret gist ([how](gists.md#3-preview-it-as-a-secret-gist)).

## What works where

| Visual | How you write it | README on GitHub | Gist | Source |
| --- | --- | --- | --- | --- |
| Picture: PNG, JPG, GIF, SVG | `![A short description](../_build/img/builder-flow.svg)` or `<img src="../_build/img/builder-flow.svg" alt="A short description">` | Documented. Use a path relative to the file | Not documented for pictures inside a gist's Markdown | [Formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax), [non-code files](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files) |
| Animated SVG picture | An SVG with CSS animation, shown as a picture | Shown as a picture. GitHub says SVG files "don't currently support inline scripting or animation", so do not promise it moves: give it a last frame that reads on its own | Not documented | [Non-code files](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files) |
| A picture for light and one for dark | `<picture>` with `<source media="(prefers-color-scheme: dark)">` | `<picture>` is documented; the colour-scheme switch is not | Not documented | [Formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) |
| Diagram: flowchart, sequence, pie and more | A ```` ```mermaid ```` code block | Documented in Markdown files | Not documented | [Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) |
| Map | A ```` ```geojson ```` or ```` ```topojson ```` code block, or a `.geojson` file | Documented. Files over 10 MB do not show | Documented for GeoJSON files in a gist | [Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), [creating gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists) |
| 3D model | An ```` ```stl ```` code block, or an `.stl` file | Documented. Files over 10 MB do not show | Not documented | [Creating diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) |
| Maths | `$...$`, `$$...$$` or a ```` ```math ```` block | Documented | Not documented | [Mathematical expressions](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) |
| Callout boxes | `> [!NOTE]`, `> [!TIP]`, `> [!IMPORTANT]`, `> [!WARNING]`, `> [!CAUTION]` | Documented. Not inside other elements; one or two a page | Not documented | [Formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) |
| Tables, task lists, footnotes | Markdown tables, `- [ ]`, `[^1]` | Documented | Not documented | [Formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) |
| A gist inside a web page | The script from the gist's **Embed** menu | A README runs no scripts: link to the gist instead | Documented, for pages that run JavaScript | [Creating gists](https://docs.github.com/en/get-started/writing-on-github/editing-and-sharing-content-with-gists/creating-gists) |
| Scripts, styles, frames | `<script>`, `<style>`, `<iframe>` | Removed: GitHub filters these tags | Same | [GitHub Flavored Markdown](https://github.github.com/gfm/#disallowed-raw-html-extension-) |

**In this repository** a README is a product page, so it uses pictures (animated SVG and animated
WebP, each with a last frame or a still that reads on its own), tables and links. Its questions are
plain headings, never folded, so the website and search engines can read them.

## Each one, working

### A picture that plays once

<p><img src="../templates/gist-visual.svg" width="640" alt="An animated card for the three ways to use a tool: Level 1, instant experience, for everyone; Level 2, assistant capability, for business users and their assistants; Level 3, engineering toolkit, for developers and coding agents. The three cards appear in turn and a line joins them."></p>

### A diagram

```mermaid
flowchart LR
  A[A job you repeat] --> B[Name the usable result]
  B --> C[Reuse first]
  C --> D[Build one SKILL.md]
  D --> E[Test in a fresh session]
  E -->|fails| D
  E -->|passes| F[A tool you save]
```

### Maths

Artifact Studio scores a template as $3 \times \text{goal fit} + 2 \times \text{reader fit}$, and takes the highest.

### A map

```geojson
{
  "type": "FeatureCollection",
  "features": [
    { "type": "Feature", "properties": { "name": "An invented example point" },
      "geometry": { "type": "Point", "coordinates": [-79.3832, 43.6532] } }
  ]
}
```

### A callout

> [!TIP]
> Preview a gist as a secret gist first. A secret gist is not listed, but anyone with the link can open it.

### A table, a task list and a footnote

| Level | For |
| --- | --- |
| 1. Instant experience | Everyone |
| 2. Assistant capability | Business users and their assistants |
| 3. Engineering toolkit | Developers and coding agents |

- [x] The README opens with how to run each level
- [ ] The paper is published as a gist[^gist]

[^gist]: Only after a secret preview: [publish a paper as a gist](gists.md).

---

**Agentic Process guides:** [Level 1, instant](1-instant.md) · [Level 2, business](2-business.md) · [Level 3, engineers](3-engineers.md) · [Gists](gists.md) · Visuals ·
[Back to the README](../README.md)
