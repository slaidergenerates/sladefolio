/**
 * Site-wide settings. Anything left as an empty string is hidden on the live
 * site (and shown greyed out while developing, so it's obvious what's missing).
 */
export const site = {
	name: 'Slade Mendoza',
	tagline: 'resumes are boring as fuck so i made this',
	url: 'https://slademendoza.com',
	description: "Slade Mendoza's resume, built as a pixel-art world you walk through.",

	/**
	 * Where the contact form posts to (a JSON endpoint such as Formspree or
	 * Web3Forms). Empty means the form is not connected yet.
	 */
	contactEndpoint: '',

	links: [
		{ id: 'email', label: 'Email', href: '' },
		{ id: 'linkedin', label: 'LinkedIn', href: '' },
		{ id: 'github', label: 'GitHub', href: '' },
		{ id: 'x', label: 'X', href: '' },
		{ id: 'youtube', label: 'YouTube', href: '' },
	],
};

export type SiteLink = (typeof site.links)[number];
