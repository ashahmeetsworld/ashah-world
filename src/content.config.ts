import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// Portfolio pieces. One markdown file = one case study at /work/<file-name>.
const work = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/work' }),
  schema: z.object({
    title: z.string(),
    summary: z.string(),
    client: z.string().default('Ashah Meets World'),
    year: z.coerce.string(),
    skill: z.enum(['Creative Direction', 'Ecosystem Design', 'Cultural Leadership', 'Campaign Marketing']),
    role: z.string().optional(),
    cover: z.string(),
    coverRatio: z.enum(['landscape', 'portrait']).default('landscape'),
    gallery: z.array(z.object({ image: z.string(), caption: z.string().optional() })).default([]),
    link: z.string().optional(),
    featured: z.boolean().default(true),
    order: z.number().default(100),
    draft: z.boolean().default(false),
    // true = the case study is its own page in src/pages/work/<file-name>.astro (a house's Brand Package), so [slug].astro skips it
    standalone: z.boolean().default(false),
    // the tab it sits under on /work/ and the home page's The work. section (20 Nov 2026)
    category: z.enum(['Worldbuilding', 'Art Direction', 'Creative Strategy']).optional(),
    // the colour its card glows in (any CSS colour); empty = its skill colour
    glow: z.string().optional(),
    // true = a 'Work in Progress' pill (WIP where space is tight) on its cards and page (20 Nov 2026)
    wip: z.boolean().default(false),
    // true = its card opens `link` (another site) in a new tab instead of a page here (21 Dec 2026: the Lucid games)
    external: z.boolean().default(false),
  }),
});

// Sales pages. One markdown file = one offer page at /<file-name>.
const offers = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/offers' }),
  schema: z.object({
    title: z.string(),
    eyebrow: z.string().optional(),
    headline: z.string(),
    subhead: z.string(),
    problem: z.object({ title: z.string(), points: z.array(z.object({ label: z.string(), text: z.string() })), thoughtsTitle: z.string().optional(), thoughts: z.array(z.object({ q: z.string(), a: z.string() })).default([]) }),
    promise: z.object({ title: z.string(), text: z.string(), outcomes: z.array(z.string()) }),
    tiers: z.array(z.object({
      stage: z.string(),
      name: z.string(),
      price: z.string(),
      text: z.string(),
      includes: z.array(z.string()).default([]),
      highlight: z.boolean().default(false),
    })),
    steps: z.array(z.object({ title: z.string(), text: z.string() })).default([]),
    transformation: z.object({ title: z.string(), before: z.array(z.string()), after: z.array(z.string()) }).optional(),
    fit: z.object({ yes: z.array(z.string()), no: z.array(z.string()) }),
    objections: z.array(z.object({ q: z.string(), a: z.string(), group: z.enum(['habit', 'anxiety']).default('anxiety') })).default([]),
    assurances: z.object({ title: z.string(), text: z.string().optional(), items: z.array(z.string()) }).optional(),
    founding: z.object({ title: z.string(), text: z.string(), perks: z.array(z.string()).default([]) }).optional(),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    cta: z.object({ title: z.string(), text: z.string(), label: z.string() }),
    draft: z.boolean().default(false),
  }),
});

// Field Notes. Each one is a cover image + a link to the post.
const notes = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/notes' }),
  schema: z.object({
    title: z.string(),
    number: z.coerce.string(),
    cover: z.string(),
    link: z.string().optional(),
    date: z.coerce.date().optional(),
  }),
});

export const collections = { work, offers, notes };
