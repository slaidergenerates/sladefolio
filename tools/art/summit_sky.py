"""Paint the overhead sky above the present-day plaza at native RPG resolution."""
from pathlib import Path
from PIL import Image, ImageDraw

DEST = Path(__file__).resolve().parents[2] / "public/art/worlds/summit/sky"
DEST.mkdir(parents=True, exist_ok=True)


def paint_cloud(filename, width, height, crown, highlights, shadow_banks, ribbons):
    """Layer sunlit billows and low shadow shelves inside one unbroken silhouette."""
    cloud = Image.new("RGBA", (width, height))
    ink = ImageDraw.Draw(cloud)
    for ellipse in crown:
        ink.ellipse(ellipse, fill="#cad9d9")
    mask = cloud.getchannel("A")
    for ellipse in crown:
        x0, y0, x1, y1 = ellipse
        ink.ellipse((x0, y0, x1 - 1, y1 - 2), fill="#e4e6d9")
    for ellipse in highlights:
        ink.ellipse(ellipse, fill="#f9ecd1")
    for contour in shadow_banks:
        ink.polygon(contour, fill="#b5cdd6")
    for contour in ribbons:
        ink.line(contour, fill="#d8dfd8")
    cloud.putalpha(mask)
    cloud.save(DEST / filename, optimize=True)


paint_cloud(
    "cumulus.png", 83, 33,
    [(2, 22, 21, 28), (10, 15, 29, 29), (19, 12, 36, 27), (23, 5, 45, 28),
     (36, 1, 58, 27), (47, 10, 65, 28), (57, 13, 71, 27), (65, 20, 78, 28),
     (17, 21, 67, 30), (67, 25, 81, 28)],
    [(10, 15, 24, 22), (24, 5, 43, 19), (36, 1, 55, 17), (56, 14, 67, 20)],
    [[(2, 26), (18, 25), (23, 26), (35, 26), (39, 24), (54, 24), (58, 21),
      (64, 22), (68, 20), (68, 24), (78, 25), (80, 29), (48, 32), (3, 30)],
     [(38, 19), (43, 18), (47, 15), (51, 15), (54, 16), (54, 18), (50, 18),
      (48, 20), (41, 20)]],
    [[(10, 24), (17, 24), (21, 23)], [(33, 28), (43, 28), (48, 27)],
     [(63, 26), (70, 26)]],
)

paint_cloud(
    "cloudbank.png", 77, 22,
    [(0, 15, 17, 19), (8, 10, 27, 19), (22, 5, 36, 19), (28, 1, 44, 18),
     (39, 4, 56, 19), (50, 9, 65, 20), (59, 13, 75, 18), (16, 14, 60, 20)],
    [(8, 10, 22, 15), (28, 1, 42, 11), (40, 4, 52, 13)],
    [[(1, 17), (17, 16), (22, 17), (30, 17), (34, 15), (41, 16), (45, 14),
      (50, 13), (57, 15), (62, 15), (70, 14), (75, 17), (76, 21), (4, 21)]],
    [[(14, 18), (21, 18)], [(35, 17), (43, 17), (48, 16)]],
)

# A low, continuous foothill silhouette. Both edges share the same height and slope.
width, height = 384, 30
horizon = Image.new("RGBA", (width, height))
ink = ImageDraw.Draw(horizon)
distant = [(0, 17), (14, 16), (24, 13), (34, 12), (40, 10), (48, 11), (55, 10),
           (69, 5), (79, 3), (86, 6), (94, 8), (102, 7), (117, 10), (125, 9),
           (138, 13), (148, 15), (161, 13), (177, 10), (190, 8), (202, 11),
           (218, 15), (225, 14), (240, 10), (251, 7), (261, 3), (271, 5),
           (280, 4), (286, 6), (296, 7), (309, 11), (323, 13), (336, 16),
           (347, 16), (364, 14), (376, 16), (384, 17)]
ink.polygon(distant + [(384, 30), (0, 30)], fill="#93aaaf")
for points in [
    [(56, 11), (69, 6), (79, 3), (77, 5), (81, 6), (75, 6), (69, 9)],
    [(241, 11), (252, 7), (261, 3), (265, 4), (259, 6), (262, 6), (255, 8)],
    [(174, 11), (190, 8), (196, 9), (188, 9), (183, 11)],
]:
    ink.polygon(points, fill="#b0bdba")
near = [(0, 23), (17, 21), (33, 19), (47, 16), (62, 16), (81, 20), (105, 22),
        (123, 20), (141, 17), (153, 14), (162, 14), (170, 16), (185, 20),
        (204, 21), (222, 19), (239, 16), (247, 16), (267, 20), (281, 22),
        (294, 21), (313, 18), (327, 16), (339, 16), (353, 20), (369, 22), (384, 23)]
ink.polygon(near + [(384, 30), (0, 30)], fill="#7f9698")
ink.polygon([(0, 27), (33, 25), (75, 26), (107, 24), (147, 25), (174, 27),
             (209, 25), (242, 23), (271, 25), (301, 26), (339, 24),
             (369, 26), (384, 27), (384, 30), (0, 30)], fill="#6f8384")
ink.line((0, 29, 383, 29), fill="#a5a59a")
horizon.save(DEST / "foothills.png", optimize=True)
