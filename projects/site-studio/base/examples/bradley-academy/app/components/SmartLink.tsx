import type { ReactNode } from "react";
import { Link } from "react-router";
import { isAppRoute, pageHref } from "../lib/paths";

/**
 * One link component for app routes, published pages on this site, and outside sites. With `newTab`, a
 * published page or an outside site opens in a new tab (a film, say, that plays on its own page).
 */
export function SmartLink({ href, children, className, newTab, "aria-label": ariaLabel }: { href: string; children: ReactNode; className?: string; newTab?: boolean; "aria-label"?: string }) {
  if (isAppRoute(href)) return <Link to={href} className={className} aria-label={ariaLabel}>{children}</Link>;
  const outside = /^https?:/.test(href);
  return (
    <a href={pageHref(href)} className={className} aria-label={ariaLabel} {...(newTab ? { target: "_blank", rel: "noopener" } : outside ? { rel: "noopener" } : {})}>
      {children}
    </a>
  );
}
