/** Where a page's Markdown copy lives: "/" is /index.md and "/tools/rare-find/" is /tools/rare-find.md. */
export const markdownPath = (path: string) => (path === "/" ? "/index.md" : `${path.replace(/\/$/, "")}.md`);
