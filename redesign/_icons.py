#!/usr/bin/env python3
"""Generates soft-3D ("clay") service icons as SVG in the Lucky Smile palette.
Output: assets/icons/<service-slug>.svg   Run: python3 _icons.py"""
from pathlib import Path

OUT = Path(__file__).parent / "assets" / "icons"

DEFS = """<defs>
  <linearGradient id="tooth" x1="0.15" y1="0.05" x2="0.85" y2="1">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".55" stop-color="#f2f8f9"/><stop offset="1" stop-color="#c9dfe3"/>
  </linearGradient>
  <radialGradient id="toothHi" cx=".32" cy=".25" r=".45">
    <stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="teal" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#72eef7"/><stop offset=".45" stop-color="#23c4d2"/><stop offset="1" stop-color="#087f8c"/>
  </linearGradient>
  <linearGradient id="tealDark" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#23c4d2"/><stop offset="1" stop-color="#06606a"/>
  </linearGradient>
  <linearGradient id="metal" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#9fb4b8"/><stop offset=".35" stop-color="#eef6f7"/><stop offset=".7" stop-color="#b9cdd1"/><stop offset="1" stop-color="#7f979c"/>
  </linearGradient>
  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#fff1b7"/><stop offset=".5" stop-color="#f3c96b"/><stop offset="1" stop-color="#d9a441"/>
  </linearGradient>
  <linearGradient id="gum" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#ffc2cc"/><stop offset="1" stop-color="#e98196"/>
  </linearGradient>
  <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#b8f5fa" stop-opacity=".75"/><stop offset="1" stop-color="#23c4d2" stop-opacity=".35"/>
  </linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4"/></filter>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#07191c" flood-opacity=".18"/></filter>
</defs>"""

# molar tooth, ~72x74, origin at top-left of its box (24,30)
TOOTH = ("M38 30C30 30 24 38 24 50C24 62 30 70 32 80C34 92 36 104 44 104C51 104 52 92 54 84C55 80 57 78 60 78"
         "C63 78 65 80 66 84C68 92 69 104 76 104C84 104 86 92 88 80C90 70 96 62 96 50C96 38 90 30 82 30"
         "C74 30 68 35 60 35C52 35 46 30 38 30Z")


def tooth(transform="", extra=""):
    t = f' transform="{transform}"' if transform else ""
    return (f'<g{t} filter="url(#soft)"><path d="{TOOTH}" fill="url(#tooth)" stroke="#c4dbdf" stroke-width="1"/>'
            f'<path d="{TOOTH}" fill="url(#toothHi)"/>'
            f'<path d="M34 44C36 37 41 34 47 35" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".9"/>{extra}</g>')


def shadow(cx=60, cy=108, rx=34, ry=6):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#07191c" opacity=".16" filter="url(#blur)"/>'


def sparkle(x, y, s=1.0, fill="url(#gold)"):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0 -10C1.5 -3 3 -1.5 10 0C3 1.5 1.5 3 0 10C-1.5 3 -3 1.5 -10 0C-3 -1.5 -1.5 -3 0 -10Z" '
            f'fill="{fill}" filter="url(#soft)"/>')


def bubble(x, y, r):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b8f5fa" opacity=".55" stroke="#23c4d2" stroke-opacity=".5"/>'
            f'<circle cx="{x - r * .35}" cy="{y - r * .35}" r="{r * .3}" fill="#fff" opacity=".9"/>')


def toothbrush(transform):
    return (f'<g transform="{transform}" filter="url(#soft)">'
            '<rect x="-5" y="0" width="10" height="64" rx="5" fill="url(#teal)"/>'
            '<rect x="-3" y="4" width="2.5" height="54" rx="1.2" fill="#fff" opacity=".45"/>'
            '<rect x="-7" y="-20" width="14" height="22" rx="5" fill="url(#tealDark)"/>'
            + "".join(f'<rect x="{-13 + i * 0}" y="{-19 + i * 5}" width="8" height="4" rx="2" fill="#b8f5fa"/>' for i in range(4))
            + '</g>')


ICONS = {
    # filling in a cavity + sparkle
    "caries-treatment": shadow() + tooth(extra='<ellipse cx="66" cy="50" rx="10" ry="7.5" fill="url(#teal)"/>'
                                         '<ellipse cx="63" cy="47.5" rx="4" ry="2.2" fill="#fff" opacity=".8"/>') + sparkle(96, 26, 1.1),
    # visible canals + endodontic file
    "root-canal-treatment": shadow() + tooth(extra='<path d="M48 52C47 66 45 82 44 96M72 52C73 66 75 82 76 96" fill="none" stroke="url(#teal)" stroke-width="5" stroke-linecap="round"/>'
                                             '<ellipse cx="60" cy="52" rx="12" ry="5" fill="url(#teal)" opacity=".85"/>')
                            + '<g transform="translate(92 18) rotate(28)" filter="url(#soft)"><rect x="-6" y="0" width="12" height="18" rx="4" fill="url(#gold)"/>'
                              '<path d="M-1.6 18L1.6 18L0.6 58L-0.6 58Z" fill="url(#metal)"/></g>',
    # restoration: brush + sparkles
    "aesthetic-restoration": shadow() + tooth() + sparkle(28, 26, 1.0) + sparkle(98, 44, .75)
                             + '<g transform="translate(94 66) rotate(-35)" filter="url(#soft)"><rect x="-4" y="0" width="8" height="44" rx="4" fill="url(#teal)"/>'
                               '<rect x="-5" y="-6" width="10" height="9" rx="2" fill="url(#metal)"/><path d="M-5 -6C-5 -16 -2 -22 0 -26C2 -22 5 -16 5 -6Z" fill="url(#gold)"/></g>',
    # child tooth with a smile + star
    "kids-dentistry": shadow() + tooth(extra='<circle cx="50" cy="56" r="3.6" fill="#07191c"/><circle cx="70" cy="56" r="3.6" fill="#07191c"/>'
                                       '<circle cx="51.2" cy="54.8" r="1.2" fill="#fff"/><circle cx="71.2" cy="54.8" r="1.2" fill="#fff"/>'
                                       '<path d="M52 65C56 70 64 70 68 65" fill="none" stroke="#07191c" stroke-width="3" stroke-linecap="round"/>'
                                       '<ellipse cx="44" cy="64" rx="4" ry="2.5" fill="#ff9fb0" opacity=".7"/><ellipse cx="76" cy="64" rx="4" ry="2.5" fill="#ff9fb0" opacity=".7"/>')
                      + '<path transform="translate(97 28) scale(1.1)" d="M0 -11L3.2 -3.5L11 -3L5 2.2L7 10L0 5.8L-7 10L-5 2.2L-11 -3L-3.2 -3.5Z" fill="url(#gold)" filter="url(#soft)"/>',
    # extraction: tilted tooth + forceps
    "tooth-extraction": shadow(56, 110, 30) + tooth("translate(-4 6) rotate(-14 60 68) scale(.86) translate(10 10)")
                        + '<g filter="url(#soft)" fill="none" stroke-linecap="round"><path d="M86 26C80 34 76 42 74 52" stroke="url(#teal)" stroke-width="8"/>'
                          '<path d="M100 32C92 38 86 46 82 56" stroke="url(#tealDark)" stroke-width="8"/>'
                          '<path d="M74 52C72 58 70 60 68 62M82 56C80 62 78 64 75 66" stroke="url(#metal)" stroke-width="6"/></g>',
    # implant: crown on a threaded screw
    "dental-implants": shadow(60, 110, 26)
                       + '<g filter="url(#soft)"><path d="M48 58L72 58L68 104C66 109 54 109 52 104Z" fill="url(#metal)"/>'
                       + "".join(f'<path d="M{48 + i * .8} {64 + i * 8}L{72 - i * .8} {60 + i * 8}" stroke="#7f979c" stroke-width="2.6" stroke-linecap="round"/>' for i in range(5))
                       + '<rect x="50" y="52" width="20" height="9" rx="3" fill="url(#teal)"/></g>'
                       + '<g filter="url(#soft)"><path d="M36 30C30 30 26 36 26 44C26 52 32 56 40 56L80 56C88 56 94 52 94 44C94 36 90 30 84 30C76 30 70 34 60 34C50 34 44 30 36 30Z" fill="url(#tooth)" stroke="#c4dbdf"/>'
                         '<path d="M36 30C30 30 26 36 26 44C26 52 32 56 40 56L80 56C88 56 94 52 94 44C94 36 90 30 84 30C76 30 70 34 60 34C50 34 44 30 36 30Z" fill="url(#toothHi)"/>'
                         '<path d="M33 40C35 36 39 34 44 35" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"/></g>',
    # cleaning: toothbrush + bubbles
    "teeth-cleaning": shadow(54, 108, 30) + tooth("translate(-8 2) scale(.92) translate(4 4)")
                      + toothbrush("translate(96 44) rotate(22)") + bubble(30, 26, 7) + bubble(44, 16, 4.5) + bubble(100, 18, 5),
    # crown: cap lifted above the prepared tooth
    "dental-crowns": shadow()
                     + '<g filter="url(#soft)"><path d="M40 70L80 70C82 82 80 104 74 104C69 104 68 94 66 86C64 82 56 82 54 86C52 94 51 104 46 104C40 104 38 82 40 70Z" fill="#dcebee" stroke="#c4dbdf"/>'
                       '<rect x="42" y="58" width="36" height="14" rx="6" fill="#e9f3f5" stroke="#c4dbdf"/></g>'
                     + '<g filter="url(#soft)" transform="translate(0 -6)"><path d="M36 22C29 22 25 29 25 38C25 46 30 52 38 52L82 52C90 52 95 46 95 38C95 29 91 22 84 22C76 22 70 27 60 27C50 27 44 22 36 22Z" fill="url(#tooth)" stroke="#c4dbdf"/>'
                       '<path d="M36 22C29 22 25 29 25 38C25 46 30 52 38 52L82 52C90 52 95 46 95 38C95 29 91 22 84 22C76 22 70 27 60 27C50 27 44 22 36 22Z" fill="url(#toothHi)"/>'
                       '<path d="M38 52L82 52" stroke="url(#teal)" stroke-width="4" stroke-linecap="round"/></g>'
                     + sparkle(102, 22, .8),
    # veneer: translucent shell in front of the tooth
    "veneers": shadow(62, 108) + tooth("translate(6 0)")
               + '<g filter="url(#soft)"><path d="M30 34C24 40 22 52 24 64C26 74 30 80 34 82C38 70 38 50 36 36Z" fill="url(#glass)" stroke="#23c4d2" stroke-width="1.5"/>'
                 '<path d="M29 44C29 40 30 38 32 37" stroke="#fff" stroke-width="2.5" stroke-linecap="round" fill="none"/></g>'
               + sparkle(98, 24, .9),
    # dentures: gum arch with a row of teeth
    "dentures": shadow(60, 104, 40, 6)
                + '<g filter="url(#soft)"><path d="M14 70C14 48 34 36 60 36C86 36 106 48 106 70C106 80 98 86 88 84C80 70 70 64 60 64C50 64 40 70 32 84C22 86 14 80 14 70Z" fill="url(#gum)"/>'
                + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="url(#tooth)" stroke="#c4dbdf"/>'
                          for x, y, w, h in [(22, 58, 13, 16), (34, 48, 13, 18), (47, 43, 13, 19), (60, 43, 13, 19), (73, 48, 13, 18), (85, 58, 13, 16)])
                + '<path d="M26 56C40 44 80 44 94 56" fill="none" stroke="#fff" stroke-width="2" opacity=".6"/></g>',
    # braces: two teeth with brackets and wire
    "braces": shadow(60, 84, 38)
              + tooth("translate(4 14) scale(.62)") + tooth("translate(42 14) scale(.62)")
              + '<g filter="url(#soft)"><path d="M18 54C40 50 80 50 104 54" fill="none" stroke="url(#metal)" stroke-width="3"/>'
                '<rect x="31" y="46" width="15" height="15" rx="3.5" fill="url(#teal)"/><rect x="69" y="46" width="15" height="15" rx="3.5" fill="url(#teal)"/>'
                '<rect x="34" y="49" width="4" height="4" rx="1" fill="#fff" opacity=".7"/><rect x="72" y="49" width="4" height="4" rx="1" fill="#fff" opacity=".7"/></g>',
    # aligner: clear tray over the tooth
    "aligners": shadow() + tooth()
                + '<g filter="url(#soft)"><path d="M36 24C27 24 19 33 19 47C19 58 24 64 27 68L93 68C96 64 101 58 101 47C101 33 93 24 84 24C75 24 69 29 60 29C51 29 45 24 36 24Z" '
                  'fill="url(#glass)" stroke="#23c4d2" stroke-width="1.6"/>'
                  '<path d="M28 40C30 33 34 30 40 30" stroke="#fff" stroke-width="3" stroke-linecap="round" fill="none" opacity=".9"/></g>'
                + sparkle(100, 86, .7),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, body in ICONS.items():
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" width="120" height="120">{DEFS}{body}</svg>'
        (OUT / f"{slug}.svg").write_text(svg, encoding="utf-8")
    print(f"{len(ICONS)} icons -> {OUT}")


if __name__ == "__main__":
    main()
