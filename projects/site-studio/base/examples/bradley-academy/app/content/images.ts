// Every large picture on the site has a slot: the page it is on, where, the picture and its alt text.
// The pictures are the owner's own. To change one, put the file in public/media/ (or the source
// project's _build/img/), point `src` at it, describe it in `alt`, and rebuild.

export type ImageSlot = {
  id: string;
  page: string;
  where: string;
  /** Path under media/ to the picture. */
  src: string;
  /** What the picture shows, for anyone who cannot see it. */
  alt: string;
  /** Where the subject should sit, so it survives a phone crop (CSS object-position). */
  focus?: string;
};

export const imageSlots: ImageSlot[] = [
  {
    id: "home-hero",
    page: "Home",
    where: "Full-screen opening scene, behind the headline",
    src: "photos/toronto.jpg",
    alt: "The Toronto skyline at night under a fiery infinity loop, reflected in still water",
    focus: "72% 55%",
  },
  {
    id: "about-portrait",
    page: "About Bradley",
    where: "The portrait in the opening scene",
    src: "shared/bradley-ross.jpg",
    alt: "Bradley Ross",
    focus: "50% 30%",
  },
  {
    id: "about-stage",
    page: "About Bradley",
    where: "Background of the research to instruction section",
    src: "photos/toronto.jpg",
    alt: "The Toronto skyline at night under a fiery infinity loop",
    focus: "50% 60%",
  },
  {
    id: "work-hero",
    page: "Work with me",
    where: "Full-screen opening scene of the Work with me page",
    src: "photos/sunset.jpg",
    alt: "Sunset over a calm lake, a rocky shore in the foreground",
    focus: "50% 35%",
  },
];

export const slot = (id: string) => {
  const s = imageSlots.find((x) => x.id === id);
  if (!s) throw new Error(`No image slot "${id}"`);
  // Photos have light WebP copies (scripts/make_webp.py): full width, and 800 pixels for phones.
  const m = s.src.match(/^photos\/(.+)\.jpg$/);
  const srcSet = m ? `photos-webp/${m[1]}-800.webp 800w, photos-webp/${m[1]}.webp 1600w` : undefined;
  return { src: m ? `photos-webp/${m[1]}.webp` : s.src, srcSet, alt: s.alt, focus: s.focus ?? "50% 50%" };
};
