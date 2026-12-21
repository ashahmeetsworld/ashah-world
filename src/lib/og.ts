// Link previews (Ashah, 21 Dec 2026): a shared link shows the same thumbnail as that page's card in The work.
// Images live in public/og/ (JPG, so every app can read them).
export function withOg(html: string, opts: { image: string; site: string; base: string; path: string }): string {
  const img = opts.site + opts.base + opts.image;
  const url = opts.site + opts.base + opts.path;
  const title = (html.match(/<title>([^<]*)<\/title>/) || [, ''])[1];
  const desc = (html.match(/<meta name="description" content="([^"]*)"/) || [, ''])[1];
  const tags = `<meta property="og:type" content="website"><meta property="og:url" content="${url}"><meta property="og:title" content="${title}"><meta property="og:description" content="${desc}"><meta property="og:image" content="${img}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="${img}">`;
  return html.replace(/<meta property="og:[^>]*>/g, '').replace('</title>', '</title>' + tags);
}
