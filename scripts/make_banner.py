"""Generate the animated profile banner (SVG with CSS and SMIL animation).

Reads images/profile-photo.jpg and writes images/profile-banner.svg. The
`banner` workflow runs this script, so the banner can be rebuilt after the
photo or the text changes.
"""

import base64
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
photo_b64 = base64.b64encode((ROOT / "images" / "profile-photo.jpg").read_bytes()).decode()

W, H = 1280, 400
FONT = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

# Network: real hosts (cyan), decoys (amber), attacker entry (rose).
_raw = {
    "a": (760, 70, "real"), "b": (880, 150, "real"), "c": (1010, 80, "decoy"),
    "d": (1150, 140, "real"), "e": (820, 260, "decoy"), "f": (960, 230, "real"),
    "g": (1100, 290, "decoy"), "h": (1220, 230, "real"), "i": (900, 345, "real"),
    "j": (1040, 360, "real"), "k": (700, 180, "real"), "x": (1250, 40, "attacker"),
}
# Keep the network clear of the text block (text ends near x = 950).
nodes = {k: (round(985 + (x - 700) * 0.47), y, kind) for k, (x, y, kind) in _raw.items()}
edges = [
    ("k", "a"), ("k", "b"), ("a", "b"), ("a", "c"), ("b", "c"), ("b", "f"), ("c", "d"),
    ("d", "f"), ("d", "h"), ("e", "b"), ("e", "f"), ("e", "i"), ("f", "g"), ("f", "j"),
    ("g", "h"), ("g", "j"), ("i", "j"), ("k", "e"), ("x", "d"), ("x", "c"),
]


def path(*keys):
    pts = [nodes[k][:2] for k in keys]
    return "M" + " L".join(f"{x},{y}" for x, y in pts)


# Legitimate traffic and the attacker's route, which deception steers into decoys.
flows = [
    (path("k", "b", "f", "j"), "#22D3EE", 6, 0),
    (path("a", "c", "d", "h"), "#22D3EE", 7, 2),
    (path("i", "e", "b", "a"), "#22D3EE", 6.5, 3.5),
    (path("h", "g", "f", "b", "k"), "#22D3EE", 8, 1),
]
attacks = [
    (path("x", "d", "f", "g"), 5, 0),   # lured into decoy g
    (path("x", "c", "b", "e"), 5, 2.5),  # lured into decoy e
]

themes = [
    "Game-theoretic cyber deception for autonomous systems",
    "Generative decoys for cyber-physical telemetry",
    "Multi-agent reinforcement learning for active defence",
    "Honest evaluation of AI security benchmarks",
    "Secure code review and application security testing",
]
CYCLE = 4.0 * len(themes)

out = []
w = out.append
w(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
  f'width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
  f'aria-label="Abidemi Kuburat Adedeji, AI security and cyber deception researcher">')
w("<title>Abidemi Kuburat Adedeji · AI Security · Cyber Deception · PhD Candidate</title>")
w("<defs>")
w('<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
  '<stop offset="0" stop-color="#0A1020"/><stop offset="0.55" stop-color="#0E1A33"/>'
  '<stop offset="1" stop-color="#101B2E"/></linearGradient>')
w('<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">'
  '<stop offset="0" stop-color="#22D3EE"/><stop offset="0.5" stop-color="#818CF8"/>'
  '<stop offset="1" stop-color="#F59E0B"/></linearGradient>')
w('<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">'
  '<stop offset="0" stop-color="#0A1020" stop-opacity="1"/>'
  '<stop offset="0.70" stop-color="#0A1020" stop-opacity="0.6"/>'
  '<stop offset="0.78" stop-color="#0A1020" stop-opacity="0"/></linearGradient>')
w('<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">'
  '<path d="M32 0H0V32" fill="none" stroke="#1E2A44" stroke-width="1"/></pattern>')
w('<radialGradient id="glow"><stop offset="0" stop-color="#22D3EE" stop-opacity="0.35"/>'
  '<stop offset="1" stop-color="#22D3EE" stop-opacity="0"/></radialGradient>')
w('<clipPath id="clip"><circle cx="190" cy="200" r="118"/></clipPath>')
w('<clipPath id="card"><rect width="1280" height="400" rx="18"/></clipPath>')
for i, (d, *_rest) in enumerate(flows):
    w(f'<path id="f{i}" d="{d}"/>')
for i, (d, *_rest) in enumerate(attacks):
    w(f'<path id="x{i}" d="{d}"/>')
w("</defs>")

w(f"""<style>
.ring {{ transform-origin: 190px 200px; animation: spin 14s linear infinite; }}
.ring2 {{ transform-origin: 190px 200px; animation: spin 22s linear infinite reverse; }}
.pulse {{ animation: pulse 3s ease-in-out infinite; }}
.decoy {{ animation: decoy 2.5s ease-in-out infinite; }}
.theme {{ opacity: 0; animation: theme {CYCLE}s infinite; }}
.reveal {{ opacity: 0; animation: reveal 1.2s ease-out forwards; }}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
@keyframes pulse {{ 0%,100% {{ opacity: .55; }} 50% {{ opacity: 1; }} }}
@keyframes decoy {{ 0%,100% {{ r: 6; opacity: .8; }} 50% {{ r: 9; opacity: 1; }} }}
@keyframes theme {{ 0% {{ opacity: 0; transform: translateY(8px); }} 4% {{ opacity: 1; transform: translateY(0); }}
  {100/len(themes)-4:.1f}% {{ opacity: 1; transform: translateY(0); }} {100/len(themes):.1f}% {{ opacity: 0; transform: translateY(-6px); }}
  100% {{ opacity: 0; }} }}
@keyframes reveal {{ from {{ opacity: 0; transform: translateX(-10px); }} to {{ opacity: 1; transform: translateX(0); }} }}
@media (prefers-reduced-motion: reduce) {{
  .ring, .ring2, .pulse, .decoy, .reveal {{ animation: none; opacity: 1; }}
  .theme {{ animation: none; }} .theme.t0 {{ opacity: 1; }}
}}
</style>""")

w('<g clip-path="url(#card)">')
w(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
w(f'<rect width="{W}" height="{H}" fill="url(#grid)" opacity="0.45"/>')

# network
w('<g opacity="0.9">')
for a, b in edges:
    (x1, y1, _), (x2, y2, _) = nodes[a], nodes[b]
    stroke = "#3B1D2A" if "x" in (a, b) else "#24365A"
    w(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="1.5"/>')
for i, (_d, colour, dur, begin) in enumerate(flows):
    w(f'<circle r="3.5" fill="{colour}"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" '
      f'rotate="auto"><mpath xlink:href="#f{i}"/></animateMotion></circle>')
for i, (_d, dur, begin) in enumerate(attacks):
    w(f'<circle r="4.5" fill="#F43F5E"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite">'
      f'<mpath xlink:href="#x{i}"/></animateMotion>'
      f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.1;0.85;1" dur="{dur}s" begin="{begin}s" '
      f'repeatCount="indefinite"/></circle>')
for _k, (x, y, kind) in nodes.items():
    if kind == "real":
        w(f'<circle cx="{x}" cy="{y}" r="14" fill="url(#glow)"/>')
        w(f'<circle cx="{x}" cy="{y}" r="5.5" fill="#22D3EE" class="pulse"/>')
    elif kind == "decoy":
        w(f'<circle cx="{x}" cy="{y}" r="16" fill="none" stroke="#F59E0B" stroke-opacity=".35" stroke-dasharray="3 4"/>')
        w(f'<circle cx="{x}" cy="{y}" r="6" fill="#F59E0B" class="decoy"/>')
    else:
        w(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="3" fill="#F43F5E" class="pulse"/>')
w("</g>")

# legend
lx, ly = 1056, 382
w(f'<g font-family="{FONT}" font-size="12" fill="#8FA3C7">')
w(f'<circle cx="{lx}" cy="{ly-4}" r="4" fill="#22D3EE"/><text x="{lx+9}" y="{ly}">host</text>')
w(f'<circle cx="{lx+60}" cy="{ly-4}" r="4" fill="#F59E0B"/><text x="{lx+69}" y="{ly}">decoy</text>')
w(f'<rect x="{lx+122}" y="{ly-8}" width="8" height="8" rx="2" fill="#F43F5E"/><text x="{lx+135}" y="{ly}">attacker</text>')
w("</g>")

w(f'<rect width="{W}" height="{H}" fill="url(#fade)"/>')

# photo with rings
w('<circle cx="190" cy="200" r="150" fill="url(#glow)" opacity="0.6"/>')
w('<circle cx="190" cy="200" r="131" fill="none" stroke="url(#ring)" stroke-width="4" '
  'stroke-dasharray="420 120" stroke-linecap="round" class="ring"/>')
w('<circle cx="190" cy="200" r="142" fill="none" stroke="#22D3EE" stroke-opacity=".35" stroke-width="1.5" '
  'stroke-dasharray="4 10" class="ring2"/>')
w('<circle cx="190" cy="200" r="121" fill="#0E1A33"/>')
w(f'<image x="72" y="82" width="236" height="236" clip-path="url(#clip)" preserveAspectRatio="xMidYMid slice" '
  f'href="data:image/jpeg;base64,{photo_b64}" xlink:href="data:image/jpeg;base64,{photo_b64}"/>')

# text
w(f'<g font-family="{FONT}">')
w('<text x="372" y="118" font-size="15" letter-spacing="3" fill="#22D3EE" font-weight="600" class="reveal">'
  'AI SECURITY · CYBER DECEPTION · ADVERSARIAL ML</text>')
w('<text x="370" y="172" font-size="46" font-weight="700" fill="#F5F7FA" class="reveal" '
  'style="animation-delay:.15s">Abidemi Kuburat Adedeji</text>')
w('<text x="372" y="210" font-size="19" fill="#C7D2E5" class="reveal" style="animation-delay:.3s">'
  'PhD Candidate, Cybersecurity &amp; AI · University of Ngaoundéré</text>')
w('<text x="372" y="238" font-size="17" fill="#8FA3C7" class="reveal" style="animation-delay:.45s">'
  'Research funded by the U.S. Army DEVCOM Army Research Laboratory</text>')
w('<rect x="372" y="264" width="44" height="3" rx="1.5" fill="#F59E0B" class="reveal" style="animation-delay:.6s"/>')
w('<text x="372" y="300" font-size="13" letter-spacing="2" fill="#F59E0B" font-weight="600" class="reveal" '
  'style="animation-delay:.6s">CURRENT RESEARCH</text>')
for i, t in enumerate(themes):
    w(f'<text x="372" y="330" font-size="21" font-weight="600" fill="#F5F7FA" class="theme t{i}" '
      f'style="animation-delay:{i*4}s">{t}</text>')
w("</g>")

w(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="18" fill="none" stroke="#24365A" stroke-width="1.5"/>')
w("</g></svg>")

dest = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "images" / "profile-banner.svg"
dest.write_text("\n".join(out), encoding="utf-8")
print(dest, dest.stat().st_size)
