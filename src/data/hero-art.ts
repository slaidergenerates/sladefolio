// Landmarks use four painted frames on a single horizontal strip.
const landmark = (world: string, height: number, fps: number) => ({
	url: `/art/worlds/${world}/hero.png`,
	w: 96,
	h: height,
	frames: 4,
	fps,
});

export const heroArt = {
	stockroom: landmark('stockroom', 110, 3),
	garage: landmark('driveway', 86, 3),
	school: landmark('highschool', 72, 3),
	conference: landmark('conference', 89, 3),
	college: landmark('mtsac', 75, 3),
	office: landmark('office', 94, 4),
	royce: landmark('ucla', 92, 4),
	writingdesk: landmark('desk', 96, 4),
	townhouse: landmark('townhouse', 93, 3),
	classroom: landmark('classroom', 82, 3),
	redacted: landmark('summit', 98, 4),
};
