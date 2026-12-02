"""Generate assets/hero.svg, the animated README banner (CSS-only SVG). Usage: python3 assets/src/make_hero.py assets/hero.svg"""
import sys

D = 14.0                      # loop length in seconds
T = [1.6, 3.4, 5.2, 7.0, 8.8]  # moment each row gets fixed
END = T[-1]

RED, GREEN, CARD, LINE = "#dc143c", "#7ee2a8", "#0f1117", "#2c3142"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

ROWS = [
    ("GRAMATYKA", "Kwiaciarnia w Kraków", "Kwiaciarnia w Krakowie"),
    ("DANE FIRMY", "NIP: brak", "NIP 525-000-00-00 · KRS ✓"),
    ("OMNIBUS", "Promocja −30%", "−30% · najniższa cena z 30 dni"),
    ("COOKIES", "Tylko „Akceptuj”", "Akceptuj | Odrzuć wszystkie"),
    ("SZYBKOŚĆ", "LCP 4,8 s", "LCP 1,9 s"),
]
RANKS = ["47", "31", "18", "9", "4", "1"]
CHIPS = ["Google AI", "ChatGPT", "Perplexity", "Claude"]
ROW_Y0, ROW_H, ROW_GAP = 80, 56, 6

css = []


def pct(t):
    return f"{max(0.0, min(100.0, t / D * 100)):.2f}%"


def kf(name, frames):
    """frames: list of (time, css-declarations)."""
    body = "".join(f"{pct(t)}{{{decl}}}" for t, decl in frames)
    css.append(f"@keyframes {name}{{{body}}}")
    css.append(f".{name}{{animation:{name} {D}s linear infinite}}")


def tr(x=0, y=0, s=None, sx=None):
    parts = [f"translate({x}px,{y}px)"]
    if s is not None:
        parts.append(f"scale({s})")
    if sx is not None:
        parts.append(f"scaleX({sx})")
    return "transform:" + " ".join(parts)


# whole dynamic layer fades out before the loop restarts, hiding the reset
kf("fade", [(0, "opacity:0"), (0.4, "opacity:1"), (D - 0.9, "opacity:1"),
            (D - 0.4, "opacity:0"), (D, "opacity:0")])

for i, t in enumerate(T):
    kf(f"hl{i}", [(0, "opacity:0"), (t - 0.8, "opacity:0"), (t - 0.6, "opacity:1"),
                  (t, "opacity:1"), (t + 0.15, "opacity:0"), (D, "opacity:0")])
    kf(f"ok{i}", [(0, "opacity:0"), (t, "opacity:0"), (t + 0.15, "opacity:1"),
                  (t + 0.9, "opacity:.45"), (D, "opacity:.45")])
    kf(f"bad{i}", [(0, "opacity:1"), (t, "opacity:1"), (t + 0.15, "opacity:0"), (D, "opacity:0")])
    kf(f"good{i}", [(0, "opacity:0;" + tr(s=.4)), (t, "opacity:0;" + tr(s=.4)),
                    (t + 0.15, "opacity:1;" + tr(s=1.3)), (t + 0.35, "opacity:1;" + tr(s=1)),
                    (D, "opacity:1;" + tr(s=1))])
    kf(f"st{i}", [(0, "opacity:0"), (t, "opacity:0"), (t + 0.25, "opacity:1"), (D, "opacity:1")])
    kf(f"bt{i}", [(0, "opacity:1"), (t, "opacity:1"), (t + 0.25, "opacity:0"), (D, "opacity:0")])
    kf(f"af{i}", [(0, "opacity:0;" + tr(x=-12)), (t + 0.05, "opacity:0;" + tr(x=-12)),
                  (t + 0.4, "opacity:1;" + tr()), (D, "opacity:1;" + tr())])

# rank counter
for k, r in enumerate(RANKS):
    s = 0 if k == 0 else T[k - 1] + 0.15
    if k == 0:
        e = T[0] + 0.15
        fr = [(0, "opacity:1;" + tr()), (e - 0.05, "opacity:1;" + tr()),
              (e + 0.15, "opacity:0;" + tr(y=-14)), (D, "opacity:0;" + tr(y=-14))]
    elif k < len(RANKS) - 1:
        e = T[k] + 0.15
        fr = [(0, "opacity:0;" + tr(y=14)), (s, "opacity:0;" + tr(y=14)),
              (s + 0.2, "opacity:1;" + tr()), (e - 0.05, "opacity:1;" + tr()),
              (e + 0.15, "opacity:0;" + tr(y=-14)), (D, "opacity:0;" + tr(y=-14))]
    else:
        fr = [(0, "opacity:0;" + tr(y=14)), (s, "opacity:0;" + tr(y=14)),
              (s + 0.25, "opacity:1;" + tr()), (D, "opacity:1;" + tr())]
    kf(f"rk{k}", fr)

bar = [(0, tr(sx=.04))]
for i, t in enumerate(T):
    bar += [(t, tr(sx=.04 + .192 * i)), (t + 0.3, tr(sx=.04 + .192 * (i + 1)))]
bar.append((D, tr(sx=1)))
kf("bar", bar)

kf("badge", [(0, "opacity:0;" + tr(s=.3)), (END + 0.35, "opacity:0;" + tr(s=.3)),
             (END + 0.6, "opacity:1;" + tr(s=1.2)), (END + 0.8, "opacity:1;" + tr(s=1)),
             (D, "opacity:1;" + tr(s=1))])
kf("busy", [(0, "opacity:1"), (END + 0.3, "opacity:1"), (END + 0.5, "opacity:0"), (D, "opacity:0")])
kf("done", [(0, "opacity:0"), (END + 0.3, "opacity:0"), (END + 0.6, "opacity:1"), (D, "opacity:1")])
kf("cl", [(0, "opacity:0"), (END + 0.9, "opacity:0"), (END + 1.2, "opacity:1"), (D, "opacity:1")])
for j in range(len(CHIPS)):
    a = END + 1.2 + j * 0.25
    kf(f"ch{j}", [(0, "opacity:0;" + tr(y=8)), (a, "opacity:0;" + tr(y=8)),
                  (a + 0.3, "opacity:1;" + tr()), (D, "opacity:1;" + tr())])

# mascot travels down the rows
def row_cy(i):
    return ROW_Y0 + i * (ROW_H + ROW_GAP) + ROW_H / 2

m = [(0, "opacity:0;" + tr()), (0.5, "opacity:1;" + tr())]
for i, t in enumerate(T):
    dy = row_cy(i) - row_cy(0)
    m += [(t - 0.7, "opacity:1;" + tr(y=dy)), (t + 0.25, "opacity:1;" + tr(y=dy))]
last = row_cy(4) - row_cy(0)
m += [(END + 0.55, "opacity:1;" + tr(y=last - 14)), (END + 0.8, "opacity:1;" + tr(y=last)),
      (END + 1.0, "opacity:1;" + tr(y=last - 7)), (END + 1.2, "opacity:1;" + tr(y=last)),
      (D, "opacity:1;" + tr(y=last))]
kf("mas", m)

# final (reduced-motion / no-animation) state = everything fixed
base = f"""
text{{font-family:{SANS}}}.mono{{font-family:{MONO}}}
.tb{{transform-box:fill-box;transform-origin:center}}
.tl{{transform-box:fill-box;transform-origin:left center}}
.bob{{animation:bob 1.2s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}
.pulse{{animation:pulse 1s ease-in-out infinite}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.25}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""

o = []
w = o.append
w('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420" '
  'role="img" aria-labelledby="t d">')
w('<title id="t">SEO-PL: SEO for Polish websites in Claude Code</title>')
w('<desc id="d">An audit of twojafirma.pl fixes five problems one by one: the city name '
  '"w Kraków" becomes "w Krakowie", the missing NIP is added and checked against the KRS '
  'register, a discount gets its Omnibus lowest price, the cookie banner gets a reject-all '
  'button, and the page loads faster. With each fix the site climbs in Google from #47 to #1, '
  'and AI assistants start citing it.</desc>')
w("<defs><style>" + base + "".join(css) + "</style>")
w('<radialGradient id="glow" cx="0" cy="1" r="0.9"><stop offset="0" stop-color="#dc143c" '
  'stop-opacity=".16"/><stop offset="1" stop-color="#dc143c" stop-opacity="0"/></radialGradient>')
w('<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
  '<circle cx="2" cy="2" r="1" fill="#ffffff" fill-opacity=".05"/></pattern>')
w("</defs>")
w('<rect width="1200" height="420" rx="24" fill="#171a24"/>')
w('<rect width="1200" height="420" rx="24" fill="url(#dots)"/>')
w('<rect width="1200" height="420" rx="24" fill="url(#glow)"/>')

# ---- left column: title
w('<text x="40" y="68" font-size="42" font-weight="800" fill="#fff" letter-spacing="-1">SEO-<tspan fill="#dc143c">PL</tspan></text>')
w('<text x="40" y="97" font-size="15.5" fill="#c9cdd8">SEO dla polskich stron. Audyt w Claude Code.</text>')
w(f'<text x="40" y="121" font-size="12" class="mono" fill="{GREEN}">30 skills · 20 agents · MIT</text>')

# ---- rank card
w(f'<rect x="40" y="148" width="360" height="206" rx="14" fill="{CARD}" stroke="{LINE}"/>')
for k, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
    w(f'<circle cx="{60 + k * 14}" cy="170" r="4.5" fill="{c}" fill-opacity=".85"/>')
w('<rect x="110" y="160" width="274" height="21" rx="10.5" fill="#1d2230"/>')
w('<text x="124" y="175" font-size="12" fill="#aab0bf">google.pl  ·  kwiaciarnia kraków</text>')
w('<text x="62" y="213" font-size="13" fill="#aab0bf">Pozycja w Google</text>')
w('<text x="62" y="232" font-size="12" class="mono" fill="#6b7180">twojafirma.pl</text>')
w('<g class="fade">')
for k, r in enumerate(RANKS):
    final = k == len(RANKS) - 1
    fill = RED if final else "#ffffff"
    op = "" if final else ' style="opacity:0"'
    w(f'<g class="rk{k} tb"{op}><text x="60" y="303" font-size="66" font-weight="800" '
      f'fill="{fill}" letter-spacing="-2">#{r}</text></g>')
w('<g class="badge tb"><rect x="268" y="252" width="100" height="34" rx="17" fill="#dc143c"/>'
  '<text x="318" y="275" font-size="15" font-weight="800" fill="#fff" text-anchor="middle">TOP 1 ★</text></g>')
w('</g>')
w(f'<rect x="62" y="321" width="316" height="8" rx="4" fill="{LINE}"/>')
w(f'<g class="fade"><rect class="bar tl" x="62" y="321" width="316" height="8" rx="4" fill="{GREEN}"/></g>')
w('<text x="62" y="345" font-size="11.5" class="mono" fill="#6b7180">każda poprawka = wyżej w wynikach</text>')

# ---- AI citation chips
w('<g class="fade">')
w('<g class="cl"><text x="40" y="386" font-size="12.5" fill="#aab0bf">Cytuje AI:</text></g>')
cx = 104
for j, name in enumerate(CHIPS):
    cw = 16 + len(name) * 6.9
    w(f'<g class="ch{j} tb"><rect x="{cx:.0f}" y="370" width="{cw:.0f}" height="24" rx="12" '
      f'fill="#16261d" stroke="{GREEN}" stroke-opacity=".6"/><text x="{cx + cw / 2:.0f}" y="386" '
      f'font-size="11.5" fill="{GREEN}" text-anchor="middle">{name}</text></g>')
    cx += cw + 6
w('</g>')

# ---- right column header
w('<text x="440" y="60" font-size="15" font-weight="700" fill="#fff">/seo-pl audit <tspan fill="#aab0bf" font-weight="400">https://twojafirma.pl</tspan></text>')
w('<g class="fade">')
w(f'<g class="busy" style="opacity:0"><circle class="pulse" cx="1062" cy="55" r="4.5" fill="{RED}"/>'
  '<text x="1160" y="60" font-size="13" fill="#aab0bf" text-anchor="end">audyt w toku…</text></g>')
w(f'<g class="done"><text x="1160" y="60" font-size="13" font-weight="700" fill="{GREEN}" text-anchor="end">5/5 naprawione ✓</text></g>')
w('</g>')

# ---- rows
for i, (tag, before, after) in enumerate(ROWS):
    y = ROW_Y0 + i * (ROW_H + ROW_GAP)
    cy = y + ROW_H / 2
    w(f'<rect x="440" y="{y}" width="720" height="{ROW_H}" rx="12" fill="{CARD}" stroke="{LINE}"/>')
    w(f'<text x="494" y="{cy + 4}" font-size="11" class="mono" fill="#8a90a0" letter-spacing="1">{tag}</text>')
    w('<g class="fade">')
    w(f'<rect class="hl{i}" style="opacity:0" x="440" y="{y}" width="720" height="{ROW_H}" rx="12" fill="{RED}" fill-opacity=".07" stroke="{RED}" stroke-width="1.5"/>')
    w(f'<rect class="ok{i}" style="opacity:.45" x="440" y="{y}" width="720" height="{ROW_H}" rx="12" fill="none" stroke="{GREEN}" stroke-width="1.5"/>')
    w(f'<g class="bad{i}" style="opacity:0"><circle cx="468" cy="{cy}" r="11" fill="{RED}"/>'
      f'<text x="468" y="{cy + 5}" font-size="14" font-weight="800" fill="#fff" text-anchor="middle">!</text></g>')
    w(f'<g class="good{i} tb"><circle cx="468" cy="{cy}" r="11" fill="{GREEN}"/>'
      f'<path d="M462.5 {cy} l3.8 3.8 l7 -7.2" fill="none" stroke="#0f1117" stroke-width="2.6" '
      f'stroke-linecap="round" stroke-linejoin="round"/></g>')
    w(f'<text class="bt{i}" style="opacity:0" x="608" y="{cy + 5.5}" font-size="16" fill="#ff8a96">{before}</text>')
    w(f'<text class="st{i}" x="608" y="{cy + 5.5}" font-size="16" fill="#6b7180" text-decoration="line-through">{before}</text>')
    w(f'<g class="af{i} tb"><text x="800" y="{cy + 5.5}" font-size="16" fill="{GREEN}">→</text>'
      f'<text x="826" y="{cy + 5.5}" font-size="16" font-weight="600" fill="#e9fff2">{after}</text></g>')
    w('</g>')

# ---- mascot: magnifying glass inspector
my = row_cy(0)
w('<g class="fade"><g class="mas">')
w(f'<g transform="translate(1128 {my})"><g class="bob">')
w('<line x1="9" y1="9" x2="19" y2="19" stroke="#e6e8ee" stroke-width="6" stroke-linecap="round"/>')
w(f'<circle cx="0" cy="0" r="14" fill="#fff" fill-opacity=".12" stroke="{RED}" stroke-width="4.5"/>')
w('<circle cx="-4.5" cy="-1" r="2.4" fill="#fff"/><circle cx="4.5" cy="-1" r="2.4" fill="#fff"/>')
w('<path d="M-4 5 q4 3.5 8 0" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>')
w('</g></g></g></g>')
w("</svg>")

# final-state mascot position for reduced motion: shift via base transform on .mas
svg = "\n".join(o).replace(
    "<style>", f"<style>.mas{{transform:translateY({last}px)}}", 1)
open(sys.argv[1], "w", encoding="utf-8").write(svg)
print(len(svg.encode()), "bytes")
