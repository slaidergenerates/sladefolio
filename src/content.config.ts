import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

/**
 * Writings: one Markdown file per post in src/content/writings/.
 *
 *   ---
 *   title: The post title
 *   date: 2026-12-01
 *   summary: One line shown in the list.   (optional)
 *   draft: true                            (optional: hides it from the live site)
 *   ---
 *   The post, written in Markdown.
 */
const writings = defineCollection({
	loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/writings' }),
	schema: z.object({
		title: z.string(),
		date: z.coerce.date(),
		summary: z.string().optional(),
		draft: z.boolean().default(false),
	}),
});

export const collections = { writings };
