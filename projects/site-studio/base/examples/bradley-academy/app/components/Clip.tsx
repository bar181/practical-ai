import { forwardRef } from "react";
import { media } from "../lib/paths";

type ClipProps = {
  /** The animated WebP under media/. The video and its still share its name: X.webm, X.mp4, X-poster.webp. */
  src: string;
  alt: string;
  width?: number;
  height?: number;
  /** On the first screen: load at once, with no controls, because the demo has its own pause button. */
  hero?: boolean;
  className?: string;
};

/**
 * A screen capture as a light video in place of an animated picture: it weighs less, its still shows
 * first, and it can be paused. Below the first screen it waits to be played and loads nothing until
 * then. The words that describe it are its accessible name.
 */
export const Clip = forwardRef<HTMLVideoElement, ClipProps>(function Clip({ src, alt, width = 390, height = 760, hero, className }, ref) {
  const stem = src.replace(/\.webp$/, "");
  // `loading` on a video is new and not yet in React's types; browsers without it fall back to preload="none".
  const lazy = hero ? {} : { loading: "lazy", controls: true };
  return (
    <video ref={ref} className={className} width={width} height={height} muted loop playsInline preload={hero ? "metadata" : "none"}
      poster={media(`${stem}-poster.webp`)} aria-label={alt} {...lazy}>
      <source src={media(`${stem}.webm`)} type="video/webm" />
      <source src={media(`${stem}.mp4`)} type="video/mp4" />
    </video>
  );
});
