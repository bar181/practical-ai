import manifest from "../content/generated/pictures.json";

type Info = { width?: number; height?: number; video?: boolean };
const all = manifest as Record<string, Info>;

/**
 * The size of a project picture, and whether a light video sits beside it. scripts/sync.mjs writes
 * the list before every build, so a page can reserve a picture's space and play a capture as a video.
 */
export const pictureInfo = (src: string): Info => all[src] ?? {};

/** The still to show for a picture: its own file, or the first frame of an animated capture. */
export const stillOf = (src: string): string => (all[src]?.video ? src.replace(/\.webp$/, "-poster.webp") : src);
