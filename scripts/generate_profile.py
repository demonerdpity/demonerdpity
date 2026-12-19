#!/usr/bin/env python3
"""Generate the Swiss-Bauhaus Pixel Poster SVG suite for demonerdpity's GitHub Profile.

Adapted from the GitSkins `swiss-bauhaus-pixel` theme generator:
- 0px Swiss grid, 846px Hero poster, crisp 1px architectural rules
- 9-row monumental pixel display wordmark (DEMONERDPITY)
- 4 orthogonal pixel weaves, 4 bespoke 16x16 project emblems
- 28x28 pixel portrait quantized from the real GitHub avatar (u/122086391)
- Light & Dark semantic token pairs, strict XML validation before write
"""

from __future__ import annotations

from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

FONT_SANS = (
    '"Inter Tight", -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", '
    '"Noto Sans CJK SC", "Helvetica Neue", Arial, sans-serif'
)
FONT_MONO = (
    '"JetBrains Mono", "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace'
)

# ---------------------------------------------------------------------------
# 9-row monumental bold pixel display font (Swiss-Bauhaus proportions)
# ---------------------------------------------------------------------------
GLYPHS_9: dict[str, list[str]] = {
    "D": [
        "######.",
        "#######",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "#######",
        "######.",
    ],
    "E": [
        "#######",
        "#######",
        "##.....",
        "######.",
        "######.",
        "##.....",
        "##.....",
        "#######",
        "#######",
    ],
    "M": [
        "##...##",
        "###.###",
        "#######",
        "##.#.##",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
    ],
    "O": [
        ".#####.",
        "#######",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "#######",
        ".#####.",
    ],
    "N": [
        "##...##",
        "###..##",
        "####.##",
        "#######",
        "##.####",
        "##..###",
        "##...##",
        "##...##",
        "##...##",
    ],
    "R": [
        "######.",
        "#######",
        "##...##",
        "#######",
        "######.",
        "##..##.",
        "##...##",
        "##...##",
        "##...##",
    ],
    "P": [
        "######.",
        "#######",
        "##...##",
        "#######",
        "######.",
        "##.....",
        "##.....",
        "##.....",
        "##.....",
    ],
    "I": [
        "######",
        "######",
        "..##..",
        "..##..",
        "..##..",
        "..##..",
        "..##..",
        "######",
        "######",
    ],
    "T": [
        "#######",
        "#######",
        "..##...",
        "..##...",
        "..##...",
        "..##...",
        "..##...",
        "..##...",
        "..##...",
    ],
    "Y": [
        "##...##",
        "##...##",
        "##...##",
        ".##.##.",
        "..###..",
        "...#...",
        "...#...",
        "...#...",
        "...#...",
    ],
    "U": [
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "##...##",
        "#######",
        ".#####.",
    ],
    "S": [
        ".#####.",
        "#######",
        "##.....",
        "######.",
        ".#####.",
        ".....##",
        "##...##",
        "#######",
        ".#####.",
    ],
    "0": [
        ".#####.",
        "#######",
        "##...##",
        "##..###",
        "##.#.##",
        "###..##",
        "##...##",
        "#######",
        ".#####.",
    ],
    "1": [
        "..##..",
        ".###..",
        "####..",
        "..##..",
        "..##..",
        "..##..",
        "..##..",
        "######",
        "######",
    ],
    "2": [
        ".#####.",
        "#######",
        "##...##",
        "....##.",
        "..###..",
        ".###...",
        "##.....",
        "#######",
        "#######",
    ],
    "3": [
        ".#####.",
        "#######",
        "##...##",
        "...###.",
        "...###.",
        ".....##",
        "##...##",
        "#######",
        ".#####.",
    ],
    "4": [
        "....##.",
        "...###.",
        "..####.",
        ".##.##.",
        "##..##.",
        "#######",
        "#######",
        "....##.",
        "....##.",
    ],
    "5": [
        "#######",
        "#######",
        "##.....",
        "######.",
        "#######",
        ".....##",
        "##...##",
        "#######",
        ".#####.",
    ],
    "6": [
        ".#####.",
        "#######",
        "##.....",
        "######.",
        "#######",
        "##...##",
        "##...##",
        "#######",
        ".#####.",
    ],
}


def fmt(n: float) -> str:
    s = f"{n:.1f}"
    return s[:-2] if s.endswith(".0") else s


def pixel_text_path(
    text: str, x: float, y: float, cw: float, ch: float, gap_cols: float = 2.0
) -> tuple[str, float]:
    """Build merged horizontal-run SVG path for 9-row pixel display text."""
    parts: list[str] = []
    cur_x = x
    for idx, ch_char in enumerate(text):
        glyph = GLYPHS_9[ch_char]
        cols = len(glyph[0])
        for r, row in enumerate(glyph):
            c = 0
            while c < cols:
                if row[c] == "#":
                    start = c
                    while c < cols and row[c] == "#":
                        c += 1
                    rx = cur_x + start * cw
                    ry = y + r * ch
                    rw = (c - start) * cw
                    parts.append(f"M{rx:.1f} {ry:.1f}h{rw:.1f}v{ch:.1f}h-{rw:.1f}z")
                else:
                    c += 1
        cur_x += cols * cw
        if idx < len(text) - 1:
            cur_x += gap_cols * cw
    return "".join(parts), cur_x - x


def grid_to_paths(
    grid: list[str],
    palette: dict[str, str],
    ox: float,
    oy: float,
    px: float,
) -> str:
    """Convert a character pixel-art grid into color-grouped crisp SVG <path> elements."""
    by_color: dict[str, list[str]] = {}
    for r, row in enumerate(grid):
        c = 0
        n = len(row)
        while c < n:
            sym = row[c]
            if sym != "." and sym in palette:
                start = c
                while c < n and row[c] == sym:
                    c += 1
                rx = ox + start * px
                ry = oy + r * px
                rw = (c - start) * px
                by_color.setdefault(palette[sym], []).append(
                    f"M{fmt(rx)} {fmt(ry)}h{fmt(rw)}v{fmt(px)}h-{fmt(rw)}z"
                )
            else:
                c += 1
    out = []
    for color, segs in by_color.items():
        out.append(f'<path fill="{color}" d="{"".join(segs)}"/>')
    return '<g shape-rendering="crispEdges">' + "".join(out) + "</g>"


# ---------------------------------------------------------------------------
# Orthogonal Bauhaus Pixel Weaves (6x6 cell grid, horizontal-run merged)
# ---------------------------------------------------------------------------
def weave_svg(
    kind: str, x: int, y: int, w: int, h: int, bg: str, fg: str, cell: int = 6
) -> str:
    """Generate crisp orthogonal pixel weave pattern (plus, cross, tartan, basket)."""
    cols = (w + cell - 1) // cell
    rows = (h + cell - 1) // cell

    def hit(r: int, c: int) -> bool:
        if kind == "plus":
            rm, cm = r % 6, c % 6
            in_a = (rm == 1 and cm in (0, 1, 2)) or (cm == 1 and rm in (0, 1, 2))
            in_b = (rm == 4 and cm in (3, 4, 5)) or (cm == 4 and rm in (3, 4, 5))
            return in_a or in_b
        if kind == "cross":
            return (r % 4 == 1) or (c % 4 == 1)
        if kind == "tartan":
            rm, cm = r % 4, c % 4
            if rm == 0:
                return cm in (2, 3)
            if rm == 1:
                return cm in (1, 2, 3)
            return cm in (0, 1)
        if kind == "basket":
            rm, cm = r % 8, c % 8
            if rm in (0, 2):
                return cm in (0, 1, 2, 3, 4, 6)
            if rm in (1, 3):
                return cm in (4, 6)
            if rm in (4, 6):
                return cm in (0, 2, 4, 5, 6, 7)
            return cm in (0, 2)
        raise ValueError(f"Unknown weave: {kind}")

    segs: list[str] = []
    for r in range(rows):
        ry = y + r * cell
        rh = min(cell, y + h - ry)
        c = 0
        while c < cols:
            if hit(r, c):
                start = c
                while c < cols and hit(r, c):
                    c += 1
                rx = x + start * cell
                rw = min((c - start) * cell, x + w - rx)
                segs.append(f"M{rx} {ry}h{rw}v{rh}h-{rw}z")
            else:
                c += 1
    return (
        f'<g shape-rendering="crispEdges">'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>'
        f'<path fill="{fg}" d="{"".join(segs)}"/>'
        f"</g>"
    )


# ---------------------------------------------------------------------------
# 28x28 Pixel Portrait — Real GitHub Avatar (u/122086391, s=96) Downsample
# ---------------------------------------------------------------------------
# Raw 28x28 RGB matrix exported from the real 96x96 avatar via
# PowerShell System.Drawing.Bitmap (HighQualityBicubic downsample).
AVATAR_RGB_28: list[str] = [
    "7D7255,7E7653,777050,756E52,68665B,8A8F99,9FA2AE,777777,9F9A86,F4EADE,F1ECE6,FBFEF2,FEFBED,D8C5BA,C19895,AD7C7D,A47376,A16A6F,98626B,905E69,875A64,81565F,734A52,50403F,424337,3F4434,414539,42423C",
    "7C7456,827A57,7C7754,747051,918F80,C4BFC0,897B74,9B9082,F6F7EC,FFFFFC,FFFFFB,FFFFF5,EAD5CD,B48987,AE7E7F,AD7C7E,A77478,A26B72,9A656E,93606C,8B5B65,81555E,7B525A,5F4A47,4B4738,484C33,484E35,444632",
    "79754C,7B774D,706D49,B4B398,FFFFFB,BDACA2,8F7761,F9F1DC,FFFFFE,F6FCF2,F3F2E5,E5D5CD,C59B9C,B1757D,AB777C,A8767A,A16E74,99676F,93616B,8E5C67,865761,7D535C,774F57,694C4C,574939,525233,4D552E,4A512C",
    "7D7D43,7A7942,A5A57E,FFFFFA,ECE4DE,836858,EBE3D0,FFFFF4,FDFDED,E9E2D4,E5D7CC,CEADAB,B8878C,B17681,AB747B,A57177,9D6C74,95656F,8D5E68,8C5A65,84555F,7D525B,754D55,704B51,5F473D,565233,555F32,4F5C2E",
    "858740,8D8F56,ECEFD5,FFFFFF,B39B97,A18A7B,FFFEF3,EFF4E7,EEE9D6,DCC5B8,D8BBB5,C09293,AD7A80,AA767D,A77079,A26D77,9B6973,92636D,895A64,885963,81555E,7A5059,734D54,6B4549,644546,524535,575930,5B6137",
    "808036,B6B689,FFFFFF,FBF2F1,B7918A,DDD2C6,E8DED2,EAEADB,D7C8BE,D5B2AF,C9A7A3,B78085,AB7479,A47378,A06C78,9E6A77,986671,92636D,865862,815860,7C545C,734C54,724D54,6B4846,64414E,5E4445,62552A,5B5323",
    "868737,DBDAB4,FFFFFF,E5D7D0,BF9E96,EFE8DC,C9BCB1,F5ECE0,C4A49F,CDA5A4,BB9594,AC787D,A87279,A47179,9B6873,9A6873,92636D,8C5F69,835760,7C535B,7B535B,714A52,714D53,6D4A4E,61404B,5D423C,AC9F63,C3C165",
    "9E9D44,F3F0D3,FFFFFF,D3C5B6,CAADA5,DFCFC5,C3AEA6,F3E2D9,BA8C8C,B98B8D,B28587,AA777E,A26C77,A36E79,95636E,966670,8D606A,845962,81565F,764D55,795159,6F4950,6F4A51,6B4850,63434B,553936,B7A76E,FEFE96",
    "D7D677,FDFAE4,FAFCF4,C6B5A0,D3B7B0,D3B4AF,C8ADA6,E7D2CA,B38081,AB7C7E,A57278,A47279,96606C,A16977,94636D,8C5D67,8E636C,80575F,7E555D,7B5159,7A5159,6B444C,6C474E,67444D,64454A,583941,947C59,FDF588",
    "F7F7A1,FFFAE2,EFE8DC,C2A794,D8B8B2,C2A29C,CDA9A4,E2C3BE,AD787B,A77275,9E6E72,91676F,724E5A,6B4A57,74575E,6E4F59,7F5C68,7F565F,754D53,755257,6E474D,6A4249,6A454B,644348,65464A,5B3948,846C52,EEEA7B",
    "F2F2A3,FFFBDF,E4D8CC,C1A292,D0ACA7,BA9A93,C9A09D,E0C4BE,A17774,B38481,825A5A,76565F,695560,493A44,34282C,32242D,4A3440,74525B,6E4A4E,6B4B4C,6F474C,764D52,6F4B4E,634547,65454A,5D3A48,857050,EBEB7D",
    "F5F2A3,F9F1D7,DACDC1,C6A797,B78D8A,C19693,B68B87,E5D0C4,C1A79A,D5B3A7,70504E,6B515B,584954,2A2327,262023,211D24,201820,4F3840,735155,7F5759,774C50,7E5658,6B4949,624544,65454D,59393E,988656,F2F188",
    "F2ED9F,ECE2C8,D8C8BD,D7B5A5,A27271,B48082,A97774,D9BEAF,E3C9B6,D3B2A1,7D5F5B,5E4754,463A45,231E1F,363036,2E2F36,17171E,3C2A32,846066,895C5E,7E4F52,83595A,674644,634644,61404C,593B32,B8AA5D,ECED7A",
    "EFE99C,D7CAB1,DBC9BF,E1C0B1,A27171,A2696D,A7706E,CAAA9B,D6B5A1,CFAD9C,654544,614859,4D3E4B,211819,33292F,22232B,14151E,442F3A,805960,825556,8A5C5E,785151,6D4E4B,624544,5A3946,745940,E4DB71,E4E765",
    "E3D791,D1B79E,F8E6DD,E2CABC,A57774,A06567,AA7970,E0C5B0,DBBFAC,B48D85,402531,5E4B60,5A4653,362B33,1F1219,211C28,342C3D,644653,784D52,553330,4D2E2B,442726,563C3B,604147,5B3D3E,AFA364,F3F370,E0DF60",
    "CFC37A,EDD5B7,FCEADE,DBC0B3,A77A77,9A6762,C39789,EACFB7,D7B7A1,8B605A,442A37,665468,503C49,473C4B,3C3342,3E394A,463A4C,6E4C58,926368,825858,714A4B,684547,5C3D40,5C3A43,70534C,D4CC77,E7EA58,DDDC5E",
    "DBCF90,FFF5D8,E3CEBF,D5B4A9,A37473,986B65,D0A899,E4CCB2,DBB8A4,9B6F6A,563D49,5D4A5C,5B4555,332841,201D3B,231F39,413043,78515C,935E63,8E5A5D,87585C,795154,623F43,5A373F,735750,C9C16E,E0E452,D5D353",
    "F6E8BF,FFECE0,D2B8AD,D4B0A4,9C696B,956365,CBA096,FBE6D0,EFD4C1,A67A78,503642,4D3C4B,614B5D,413758,191D4A,272548,564255,835761,945B61,8D565B,865659,6D4749,58393A,5E3C40,66474D,AC9E6D,DCDD5D,D2D24C",
    "FEF2D9,E3C8C0,DBC0B7,BF968D,9D6367,935B62,9F7773,8C796E,523E37,573B3C,361D27,422C3A,624C60,524368,2A2954,413958,614857,875B5F,8F595A,895458,7F5357,654246,583B3D,57393D,573A44,836F5C,BAB15F,C3BF4E",
    "DFC8B6,D1B7A7,E4C1BA,A0696C,985D63,AB8381,A68E88,342421,291B24,2C2126,694B50,6F4952,5B404F,684B64,634960,614555,5A363D,7A4F4D,8D5C59,855558,714B52,5B3C44,5B3C41,52373F,4E3639,715955,9E8B68,A59A47",
    "C8A89A,FBDCD1,AD8781,8D5C5E,B68E8F,F8EFE4,E2D6CA,40322B,231117,361C20,99696C,A66F71,875D5D,8B5D64,8C5B66,7E4C56,7B4A4F,885658,88575B,794E55,73515B,61444D,5A3C41,513638,4C3437,563D42,8D7A54,B5AE49",
    "FAE6D6,DEC8BB,B29A92,D4C0BB,FCF1EA,FFFAEF,F4E5D9,947D77,3A1F22,7B575B,A86E71,A96868,9A6762,986060,9F6266,995E63,915B60,865257,794A51,795561,755766,604651,583C42,5A4042,523A3D,4A303B,66513D,9E9148",
    "B39A8E,C8ADA5,FFFBF5,FFF9F2,FFF9F1,E7D7CE,EDCFC7,B8928E,4E2A2D,623F41,A1696D,A7686B,986567,824C56,854F56,89555A,814F53,754447,764C53,785869,6F5667,614955,54393F,5B4049,634B4E,4B3238,422830,705B4E",
    "E8DAD0,AC867D,D3B9AE,FFF7F3,D5B5C1,A68A90,E2CDC7,AF726F,762E2A,380C0C,533134,9D696D,9D5E66,8C5B60,815155,7A494D,7A4C4F,7B5053,78515B,755367,6F5161,684A58,553842,573946,624952,3A272C,3A242F,4B313C",
    "D18180,F0D8C9,8E7D74,A17B82,AB7F91,B18697,EBCAC8,B88C7F,B45D57,631C24,24090B,633F40,995D64,8F5B5D,905C5D,8B585A,805154,764B4D,704953,735064,6E4C5E,6B4C5A,563A46,513441,563D49,301D24,412B30,452B30",
    "D24B44,BB6868,A17681,5C343E,8E616D,B38D98,DAC1B5,D7B3A1,E7A69E,6C252E,390D14,2B1010,6E494C,8F5960,8C5558,875456,7B4C4F,774B4C,714A53,6F4E62,6A4B5B,664A57,5B404C,4D343E,39212A,3D242A,391E24,44282D",
    "C65749,D64752,9E3E4E,946A71,633745,8D7074,CDAD9C,B9605A,D48B87,845052,531924,310B10,361F21,7F555E,87545C,815259,7B5158,724B52,6E4B57,6F4F61,694B5B,644A57,604752,4B373E,392227,492930,321016,3E2023",
    "CA5658,C95E58,A94948,8A414E,866272,653B41,B35052,BB4447,993A3F,844D52,733441,47121E,1B080C,4C3139,7C535E,754D59,6F4C58,6A4B58,674A58,684A5C,624756,5F4752,563F49,3C2B2F,473034,36151B,341015,442628",
]


def quantize_avatar(k: int = 14) -> tuple[dict[str, str], list[str]]:
    """Deterministically boost contrast, k-means quantize to k colors, return palette + 28x28 grid."""
    raw = [
        [tuple(int(c[i : i + 2], 16) for i in (0, 2, 4)) for c in row.split(",")]
        for row in AVATAR_RGB_28
    ]
    assert len(raw) == 28 and all(len(r) == 28 for r in raw)

    def enhance(p: tuple[int, int, int]) -> tuple[int, int, int]:
        r, g, b = p
        lum = 0.299 * r + 0.587 * g + 0.114 * b
        r = lum + (r - lum) * 1.18
        g = lum + (g - lum) * 1.18
        b = lum + (b - lum) * 1.18
        r = (r - 128) * 1.14 + 128 + 10
        g = (g - 128) * 1.14 + 128 + 10
        b = (b - 128) * 1.14 + 128 + 10
        return tuple(max(0, min(255, round(v))) for v in (r, g, b))  # type: ignore[return-value]

    def dist(a: tuple[float, ...], b: tuple[float, ...]) -> float:
        return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2

    px = [[enhance(p) for p in row] for row in raw]
    pts = [p for row in px for p in row]

    # Deterministic farthest-point (k-means++ style) seed selection
    centers: list[tuple[float, ...]] = [
        max(pts, key=lambda p: sum(dist(p, q) for q in pts[::29]))
    ]
    while len(centers) < k:
        centers.append(max(pts, key=lambda p: min(dist(p, c) for c in centers)))

    for _ in range(60):
        groups: list[list[tuple[int, int, int]]] = [[] for _ in range(k)]
        for p in pts:
            groups[min(range(k), key=lambda j: dist(p, centers[j]))].append(p)
        new = [
            tuple(sum(c[j] for c in g) / len(g) for j in range(3)) if g else centers[i]
            for i, g in enumerate(groups)
        ]
        if new == centers:
            break
        centers = new

    roundc = lambda c: tuple(max(0, min(255, round(v))) for v in c)
    grid_rgb = [[min(centers, key=lambda c: dist(p, c)) for p in row] for row in px]
    colors = sorted(
        {roundc(c) for row in grid_rgb for c in row},
        key=lambda c: (0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2], c),
    )
    syms = "0123456789ABCDEF"
    palette = {syms[i]: "#%02X%02X%02X" % c for i, c in enumerate(colors)}
    index = {c: syms[i] for i, c in enumerate(colors)}
    grid = ["".join(index[roundc(c)] for c in row) for row in grid_rgb]
    return palette, grid


AVATAR_PALETTE, AVATAR_GRID = quantize_avatar(14)
assert len(AVATAR_GRID) == 28 and all(len(r) == 28 for r in AVATAR_GRID)
assert len(AVATAR_PALETTE) == 14

# ---------------------------------------------------------------------------
# 16x16 Bespoke Bauhaus Pixel Emblems for the 4 Flagship Project Cards
# ---------------------------------------------------------------------------
# 01: LX Pure Desktop — beamed eighth note (desktop music player)
EMBLEM_LX_PAL = {"W": "#FFFFFF", "C": "#38BDF8"}
EMBLEM_LX = [
    "................",
    "...WWWWWWWWWW...",
    "...WW......WW...",
    "...WW......WW...",
    "...WW......WW...",
    "...WW......WW...",
    "...WW......WW...",
    "...WW......WW...",
    "...WW......WW...",
    "...WW......WW...",
    "...WW......WW...",
    "..CCCC....CCCC..",
    ".CCCCC....CCCCC.",
    ".CCCCC....CCCCC.",
    "..CCC......CCC..",
    "................",
]

# 02: Smart Desktop Assistant — clipboard history + organizer sheet
EMBLEM_ASSISTANT_PAL = {"W": "#FFFFFF", "C": "#38BDF8", "Y": "#F5B700"}
EMBLEM_ASSISTANT = [
    "................",
    ".....YYYYYY.....",
    "....Y......Y....",
    "..WWWWWWWWWWWW..",
    "..W..........W..",
    "..W.CCCCCCCC.W..",
    "..W..........W..",
    "..W.WWWWWWWW.W..",
    "..W..........W..",
    "..W.CCCCCC...W..",
    "..W..........W..",
    "..W.WWWWWWWW.W..",
    "..W..........W..",
    "..W.CCCC.....W..",
    "..WWWWWWWWWWWW..",
    "................",
]

# 03: Blog Format Tool — Markdown page with folded corner & text lines
EMBLEM_BLOG_PAL = {"W": "#FFFFFF", "C": "#38BDF8", "Y": "#F5B700"}
EMBLEM_BLOG = [
    "................",
    "...WWWWWWWWW....",
    "...W.......WW...",
    "...W.......W.W..",
    "...W.......WWW..",
    "...W.YYYYY.W....",
    "...W.......W....",
    "...W.WWWWW.W....",
    "...W.WWWWW.W....",
    "...W.......W....",
    "...W.CCCCC.W....",
    "...W.CCCCC.W....",
    "...W.CCCC..W....",
    "...W.......W....",
    "...WWWWWWWWW....",
    "................",
]

# 04: Convertible Bond Analytics — rising candlestick quant chart
EMBLEM_QUANT_PAL = {
    "W": "#FFFFFF",
    "G": "#22C98A",
    "R": "#E45847",
    "Y": "#F5B700",
    "C": "#38BDF8",
}
EMBLEM_QUANT = [
    "................",
    ".............W..",
    ".............W..",
    ".........W..CCC.",
    ".........W..CCC.",
    ".....W..YYY.CCC.",
    ".W...W..YYY.CCC.",
    ".W..RRR.YYY.CCC.",
    "GGG.RRR.YYY..W..",
    "GGG.RRR.YYY..W..",
    "GGG.RRR..W...W..",
    "GGG.RRR..W...W..",
    "GGG..W...W...W..",
    "GGG..W..........",
    ".W..............",
    "................",
]

for name, grid in [
    ("lx", EMBLEM_LX),
    ("assistant", EMBLEM_ASSISTANT),
    ("blog", EMBLEM_BLOG),
    ("quant", EMBLEM_QUANT),
]:
    assert len(grid) == 16 and all(len(r) == 16 for r in grid), f"Bad emblem: {name}"

# ---------------------------------------------------------------------------
# Theme palettes (semantic tokens matching swiss-bauhaus-pixel meta.json)
# ---------------------------------------------------------------------------
THEMES = {
    "light": {
        "bg": "#FAF9F5",
        "card_bg": "#FFFFFF",
        "surface": "#FFFFFF",
        "border": "#0A0A0A",
        "rule_soft": "#D4D4D8",
        "text": "#0A0A0A",
        "text_sub": "#3F3F46",
        "text_muted": "#71717A",
        "hero_weave_bg": "#7CC4FA",
        "hero_weave_fg": "#4CA4EC",
        "portrait_bg": "#FFFDF8",
        "portrait_shadow": "#0A0A0A",
        "btn_primary_bg": "#0A0A0A",
        "btn_primary_fg": "#FFFFFF",
        "btn_primary_dot": "#38BDF8",
        "btn_primary_border": "#0A0A0A",
        "btn_bg": "#FFFFFF",
        "btn_border": "#0A0A0A",
        "accent": "#00A3CC",
    },
    "dark": {
        "bg": "#101115",
        "card_bg": "#101115",
        "surface": "#16181F",
        "border": "#2E313D",
        "rule_soft": "#232631",
        "text": "#F4F4F6",
        "text_sub": "#B4B6C2",
        "text_muted": "#7C8091",
        "hero_weave_bg": "#14243A",
        "hero_weave_fg": "#1F3C63",
        "portrait_bg": "#181A22",
        "portrait_shadow": "#0A0A0A",
        "btn_primary_bg": "#38BDF8",
        "btn_primary_fg": "#0A0A0A",
        "btn_primary_dot": "#0A0A0A",
        "btn_primary_border": "#2E313D",
        "btn_bg": "#14161C",
        "btn_border": "#2E313D",
        "accent": "#38BDF8",
    },
}


# ---------------------------------------------------------------------------
# SVG Builders
# ---------------------------------------------------------------------------
def build_hero(mode: str) -> str:
    t = THEMES[mode]
    mini_mark, _ = pixel_text_path("DEMONERDPITY", 20.0, 11.0, 1.32, 1.3, gap_cols=2.0)
    big_mark, _ = pixel_text_path("DEMONERDPITY", 24.0, 115.0, 5.32, 5.32, gap_cols=1.6)
    right_weave = weave_svg(
        "plus", 589, 37, 256, 193, t["hero_weave_bg"], t["hero_weave_fg"], cell=6
    )

    # 28x28 quantized real-avatar portrait at 4px/cell = 112x112 centered in 142x142 frame
    portrait = grid_to_paths(AVATAR_GRID, AVATAR_PALETTE, 661.5, 70.0, 4)

    # Bottom 4-column metric bar (4 equal columns across 846px, real public data only)
    metrics = [
        ("#00A3CC", "25", "Public Repos", "Kotlin · Rust · Python · Vue"),
        ("#2370E8", "04", "Featured Tools", "Desktop · CLI · Quant"),
        ("#2BA676", "03", "GitHub Stars", "Tauri · Rust · Python"),
        ("#F5B700", "RUST", "Core Stack", "Kotlin · Python · Vue"),
    ]
    col_starts = [0, 212, 423, 634]
    metric_lines: list[str] = []
    for idx, (dot_color, val, label, sub) in enumerate(metrics):
        cx = col_starts[idx]
        if idx > 0:
            metric_lines.append(
                f'  <line x1="{cx + 0.5}" y1="230.5" x2="{cx + 0.5}" y2="293.5" stroke="{t["border"]}" stroke-width="1"/>'
            )
        pad_x = cx + 16
        metric_lines.append(
            f'  <rect x="{pad_x}" y="242" width="6" height="6" fill="{dot_color}" shape-rendering="crispEdges"/>'
        )
        m_path, m_w = pixel_text_path(val, float(pad_x), 254.0, 2.35, 2.6, gap_cols=1.2)
        metric_lines.append(
            f'  <path fill="{t["text"]}" shape-rendering="crispEdges" d="{m_path}"/>'
        )
        tx = int(round(pad_x + m_w + 10))
        metric_lines.append(
            f'  <text x="{tx}" y="263" font-family=\'{FONT_SANS}\' font-size="11.5" font-weight="700" fill="{t["text"]}">{label}</text>'
        )
        metric_lines.append(
            f'  <text x="{tx}" y="277" font-family=\'{FONT_SANS}\' font-size="10" fill="{t["text_muted"]}">{sub}</text>'
        )

    metrics_block = "\n".join(metric_lines)

    # Top-right handle pill inside x=589..845 (right edge at 830.5)
    pill_x, pill_w = 644.5, 186

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="846" height="294" viewBox="0 0 846 294" role="img" aria-label="demonerdpity (CC) — Desktop Tools, Quant Analytics &amp; Developer Utilities">
  <title>demonerdpity (CC) — Desktop Tools, Quant Analytics &amp; Developer Utilities</title>
  <style>
    @keyframes calmCursor {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0.15; }}
    }}
    .cursor {{ animation: calmCursor 1.4s steps(1, end) infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .cursor {{ animation: none !important; }}
    }}
  </style>

  <!-- Base Poster Surface (0px crisp Swiss corners) -->
  <rect x="0.5" y="0.5" width="845" height="293" fill="{t["bg"]}"/>

  <!-- Right Bauhaus Pixel Weave Field -->
  {right_weave}

  <!-- Structural Grid Rules -->
  <rect x="0.5" y="0.5" width="845" height="293" fill="none" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="0.5" y1="36.5" x2="845.5" y2="36.5" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="588.5" y1="36.5" x2="588.5" y2="230.5" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="0.5" y1="230.5" x2="845.5" y2="230.5" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Top Masthead Bar -->
  <path fill="{t["text"]}" shape-rendering="crispEdges" d="{mini_mark}"/>
  <text x="166" y="22.5" font-family='{FONT_MONO}' font-size="11" fill="{t["text_muted"]}">(CC · desktop tools · quant)</text>
  <text x="572" y="22.5" text-anchor="end" font-family='{FONT_MONO}' font-size="10.5" font-weight="600" fill="{t["text_sub"]}">(Kotlin · Rust · Python · Vue)</text>

  <rect x="{pill_x}" y="8.5" width="{pill_w}" height="20" fill="{t["bg"] if mode == "dark" else "#FFFFFF"}" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="{int(pill_x + 8.5)}" y="15" width="7" height="7" fill="{t["accent"]}" shape-rendering="crispEdges"/>
  <text x="{int(pill_x + 21.5)}" y="22" font-family='{FONT_MONO}' font-size="10.5" font-weight="600" fill="{t["text"]}">github.com/demonerdpity</text>

  <!-- Left Poster Lockup -->
  <text x="24" y="60" font-family='{FONT_SANS}' font-size="14" font-weight="600" fill="{t["text"]}">Desktop Tools, Quant Analytics &amp; Developer Utilities</text>
  <text x="24" y="79" font-family='{FONT_SANS}' font-size="12.5" fill="{t["text_sub"]}">Kotlin · Rust · Python · Vue — Practical desktop apps,</text>
  <text x="24" y="96" font-family='{FONT_SANS}' font-size="12.5" fill="{t["text_sub"]}">quant pipelines &amp; workflow plugins.</text>

  <!-- Monumental 9-Row Pixel Display Wordmark -->
  <path fill="{t["text"]}" shape-rendering="crispEdges" d="{big_mark}"/>

  <!-- Crisp Terminal / Bio Box -->
  <rect x="24.5" y="186.5" width="538" height="28" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>
  <text x="36" y="204.5" font-family='{FONT_MONO}' font-size="11.5" fill="{t["text"]}"><tspan fill="{t["accent"]}" font-weight="700">$</tspan> desktop tools · quant analytics · developer utilities <tspan class="cursor" fill="{t["text"]}">▌</tspan></text>

  <!-- Framed Bauhaus Pixel Avatar Portrait on Right (real GitHub avatar) -->
  <rect x="650" y="64" width="142" height="142" fill="{t["portrait_shadow"]}" shape-rendering="crispEdges"/>
  <rect x="646.5" y="60.5" width="142" height="142" fill="{t["portrait_bg"]}" stroke="{t["border"]}" stroke-width="1"/>
  {portrait}
  <text x="655" y="195" font-family='{FONT_MONO}' font-size="9.5" fill="{t["text_muted"]}">(@demonerdpity · CC)</text>
  <rect x="775" y="188" width="6" height="6" fill="{t["accent"]}" shape-rendering="crispEdges"/>

  <!-- Bottom 4-Column Metric Bar -->
{metrics_block}
</svg>
"""


def build_button_primary(mode: str, label: str, width: int, aria: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="30" viewBox="0 0 {width} 30" role="img" aria-label="{aria}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" fill="{t["btn_primary_bg"]}" stroke="{t["btn_primary_border"]}" stroke-width="1"/>
  <rect x="11" y="12" width="6" height="6" fill="{t["btn_primary_dot"]}" shape-rendering="crispEdges"/>
  <text x="24" y="19" font-family='{FONT_MONO}' font-size="11.5" font-weight="700" fill="{t["btn_primary_fg"]}">{label} &#8599;</text>
</svg>
"""


def build_button_secondary(
    mode: str, tag: str, label: str, width: int, aria: str
) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="30" viewBox="0 0 {width} 30" role="img" aria-label="{aria}">
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" fill="{t["btn_bg"]}" stroke="{t["btn_border"]}" stroke-width="1"/>
  <text x="11" y="19" font-family='{FONT_MONO}' font-size="11" fill="{t["text_muted"]}">({tag}) <tspan font-family='{FONT_SANS}' font-size="12" font-weight="600" fill="{t["text"]}">{label}</tspan></text>
  <text x="{width - 10}" y="19" text-anchor="end" font-family='{FONT_MONO}' font-size="11" fill="{t["text_muted"]}">&#8599;</text>
</svg>
"""


def build_section_header(
    mode: str,
    tag: str,
    title: str,
    right_note: str,
    accent: str,
    title_x: int,
) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="846" height="34" viewBox="0 0 846 34" role="img" aria-label="{title}">
  <line x1="0" y1="6.5" x2="846" y2="6.5" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="0" y="17" width="7" height="7" fill="{accent}" stroke="{t["border"]}" stroke-width="0.8" shape-rendering="crispEdges"/>
  <text x="15" y="25" font-family='{FONT_MONO}' font-size="11.5" font-weight="600" fill="{t["text_muted"]}">({tag})</text>
  <text x="{title_x}" y="25" font-family='{FONT_SANS}' font-size="14" font-weight="700" fill="{t["text"]}">{title}</text>
  <text x="846" y="25" text-anchor="end" font-family='{FONT_MONO}' font-size="11" fill="{t["text_muted"]}">({right_note})</text>
</svg>
"""


def build_card(
    mode: str,
    *,
    title: str,
    category: str,
    link_label: str,
    line1: str,
    line2: str,
    spec: str,
    weave_kind: str,
    weave_light: tuple[str, str],
    weave_dark: tuple[str, str],
    dot_light: str,
    dot_dark: str,
    emblem_grid: list[str],
    emblem_pal: dict[str, str],
) -> str:
    t = THEMES[mode]
    wbg, wfg = weave_light if mode == "light" else weave_dark
    dot = dot_light if mode == "light" else dot_dark
    pill_w = 16 + len(category) * 6
    weave = weave_svg(weave_kind, 1, 1, 415, 54, wbg, wfg, cell=6)
    emblem = grid_to_paths(emblem_grid, emblem_pal, 363.0, 7.0, 2.5)
    aria = f"{title} — {category.split(') ', 1)[-1]}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="417" height="194" viewBox="0 0 417 194" role="img" aria-label="{aria}">
  <title>{aria}</title>
  <rect x="0.5" y="0.5" width="416" height="193" fill="{t["card_bg"]}"/>
  {weave}
  <line x1="0.5" y1="54.5" x2="416.5" y2="54.5" stroke="{t["border"]}" stroke-width="1"/>
  <line x1="18" y1="154.5" x2="399" y2="154.5" stroke="{t["rule_soft"]}" stroke-width="1"/>
  <rect x="0.5" y="0.5" width="416" height="193" fill="none" stroke="{t["border"]}" stroke-width="1"/>

  <!-- Top Left Index Pill on Weave Band -->
  <rect x="16" y="16" width="{pill_w}" height="22" fill="#0A0A0A"/>
  <text x="24" y="30.5" font-family='{FONT_MONO}' font-size="10.5" font-weight="600" fill="#FFFFFF">{category}</text>

  <!-- Top Right Framed 16x16 Bauhaus Pixel Emblem -->
  <rect x="361" y="5" width="44" height="44" fill="#0A0A0A"/>
  {emblem}

  <!-- Project Title & Crisp Two-Line Copy -->
  <text x="18" y="84" font-family='{FONT_SANS}' font-size="{18.5 if len(title) > 22 else 20}" font-weight="800" letter-spacing="-0.4" fill="{t["text"]}">{title}</text>
  <text x="399" y="82" text-anchor="end" font-family='{FONT_MONO}' font-size="11" font-weight="600" fill="{t["text_sub"]}">{link_label} &#8599;</text>

  <text x="18" y="110" font-family='{FONT_SANS}' font-size="12.5" fill="{t["text_sub"]}">{line1}</text>
  <text x="18" y="129" font-family='{FONT_SANS}' font-size="12.5" fill="{t["text_sub"]}">{line2}</text>

  <!-- Bottom Spec Strip -->
  <rect x="18" y="169" width="6" height="6" fill="{dot}" stroke="#0A0A0A" stroke-width="0.6" shape-rendering="crispEdges"/>
  <text x="31" y="176" font-family='{FONT_MONO}' font-size="10.5" fill="{t["text_muted"]}">{spec}</text>
  <text x="399" y="176" text-anchor="end" font-family='{FONT_MONO}' font-size="12" font-weight="700" fill="{t["text"]}">&#8594;</text>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    files: dict[str, str] = {}

    for mode in ("light", "dark"):
        files[f"hero-{mode}.svg"] = build_hero(mode)

        files[f"btn-github-{mode}.svg"] = build_button_primary(
            mode, "@demonerdpity", 150, "github @demonerdpity"
        )
        files[f"btn-repos-{mode}.svg"] = build_button_secondary(
            mode, "repos", "25 Public Repos", 186, "repos 25 Public Repos"
        )
        files[f"btn-lx-{mode}.svg"] = build_button_secondary(
            mode, "desktop", "LX Pure Desktop", 198, "desktop LX Pure Desktop"
        )
        files[f"btn-assistant-{mode}.svg"] = build_button_secondary(
            mode, "assistant", "Smart Assistant", 212, "assistant Smart Assistant"
        )

        files[f"sec-work-{mode}.svg"] = build_section_header(
            mode,
            "projects",
            "Selected Projects &amp; Desktop Tools",
            "04 featured repos",
            "#00A3CC",
            104,
        )
        files[f"sec-live-{mode}.svg"] = build_section_header(
            mode,
            "telemetry",
            "Live GitHub Telemetry",
            "auto-sync every 6h",
            "#2BA676",
            104,
        )

        files[f"card-lx-pure-{mode}.svg"] = build_card(
            mode,
            title="LX Pure Desktop",
            category="(01) Desktop Music Player",
            link_label="@demonerdpity",
            line1="Lightweight desktop music player with LX playlist",
            line2="sync compatibility.",
            spec="Kotlin · Desktop Music · LX Playlist Sync",
            weave_kind="cross",
            weave_light=("#2370E8", "#5393F5"),
            weave_dark=("#1D4ED8", "#3B82F6"),
            dot_light="#2370E8",
            dot_dark="#1D4ED8",
            emblem_grid=EMBLEM_LX,
            emblem_pal=EMBLEM_LX_PAL,
        )
        files[f"card-assistant-{mode}.svg"] = build_card(
            mode,
            title="Smart Desktop Assistant",
            category="(02) Desktop Assistant",
            link_label="@demonerdpity",
            line1="Clipboard history &amp; file organizer assistant",
            line2="(Python + Rust/Tauri).",
            spec="Python · Rust/Tauri · 2 ★",
            weave_kind="plus",
            weave_light=("#F3ACF0", "#D97AD5"),
            weave_dark=("#D88AD4", "#A855A3"),
            dot_light="#D97AD5",
            dot_dark="#D88AD4",
            emblem_grid=EMBLEM_ASSISTANT,
            emblem_pal=EMBLEM_ASSISTANT_PAL,
        )
        files[f"card-blog-tool-{mode}.svg"] = build_card(
            mode,
            title="Blog Format Tool",
            category="(03) Rust CLI Tool",
            link_label="@demonerdpity",
            line1="Convert local Markdown &amp; image links into",
            line2="structured blog format.",
            spec="Rust · CLI · 1 ★",
            weave_kind="tartan",
            weave_light=("#2BA676", "#2370E8"),
            weave_dark=("#1E825C", "#1D4ED8"),
            dot_light="#2BA676",
            dot_dark="#1E825C",
            emblem_grid=EMBLEM_BLOG,
            emblem_pal=EMBLEM_BLOG_PAL,
        )
        files[f"card-cb-quant-{mode}.svg"] = build_card(
            mode,
            title="Convertible Bond Analytics",
            category="(04) Quant Analytics",
            link_label="@demonerdpity",
            line1="Convertible bond market scraper &amp; quantitative",
            line2="analysis toolkit.",
            spec="Python · Quant Data · Scraping &amp; Analysis",
            weave_kind="basket",
            weave_light=("#F5B700", "#DE7E12"),
            weave_dark=("#D99B00", "#B45309"),
            dot_light="#F5B700",
            dot_dark="#D99B00",
            emblem_grid=EMBLEM_QUANT,
            emblem_pal=EMBLEM_QUANT_PAL,
        )

    for fname, content in files.items():
        ET.fromstring(content)
        (ASSETS / fname).write_text(content, encoding="utf-8", newline="\n")

    print(
        f"Generated and XML-validated {len(files)} SVGs in {ASSETS} "
        f"(avatar palette: {len(AVATAR_PALETTE)} colors, 28x28)"
    )


if __name__ == "__main__":
    main()
