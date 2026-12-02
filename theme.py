"""Professional dark space theme: restrained palette, clean type, hairline cards, a subtle starfield and Earth-horizon glow.
Pure CSS (no extra packages). Call apply_theme() once at the top of main.py."""
from __future__ import annotations

import html
import random

import streamlit as st

ANIMATE = True   # False = completely still (the starfield no longer drifts)

FONT_IMPORT = ("@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600"
               "&family=Space+Grotesk:wght@500;600;700&display=swap');")


def _stars(seed: int, count: int, size: tuple[float, float], tile: int, alpha: tuple[float, float],
           tints: list[tuple[int, int, int]]) -> str:
    """One tile of stars as stacked radial gradients. The tile repeats, so a drift of exactly one tile loops seamlessly."""
    rng = random.Random(seed)
    out = []
    for _ in range(count):
        x, y = rng.randint(6, tile - 6), rng.randint(6, tile - 6)
        s = round(rng.uniform(*size), 1)
        r, g, b = rng.choice(tints)
        out.append(f"radial-gradient({s}px {s}px at {x}px {y}px, rgba({r},{g},{b},{rng.uniform(*alpha):.2f}) 45%, transparent 100%)")
    return ",".join(out)


FAR_TILE, NEAR_TILE = 640, 760

CSS = """
:root {
  --bg: #04060b; --text: #f2f5fa; --muted: #8b95a7; --faint: #5d6778;
  --line: rgba(255, 255, 255, 0.09); --line-2: rgba(255, 255, 255, 0.20);
  --surface: rgba(14, 19, 31, 0.72); --surface-2: rgba(22, 29, 46, 0.80);
  --accent: #6ea8ff; --warm: #ff9f43;
  --display: 'Space Grotesk', 'Inter', system-ui, sans-serif;
  --body: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif;
}

/* ============ background: deep space, faint stars, Earth-limb glow ============ */
.stApp {
  background:
    radial-gradient(1200px 540px at 50% -10%, rgba(70, 110, 255, 0.17), transparent 62%),
    radial-gradient(760px 420px at 100% 0%, rgba(140, 90, 255, 0.08), transparent 60%),
    var(--bg);
  background-attachment: fixed;
}
.stApp::before, .stApp::after {
  content: ""; position: fixed; left: 0; top: 0; width: 100%; pointer-events: none; z-index: 0;
}
.stApp::before {
  height: calc(100% + __FAR_TILE__px);
  background-image: __FAR__;
  background-size: __FAR_TILE__px __FAR_TILE__px;
  animation: drift-far 360s linear infinite;
}
.stApp::after {
  height: calc(100% + __NEAR_TILE__px);
  background-image: __NEAR__;
  background-size: __NEAR_TILE__px __NEAR_TILE__px;
  animation: drift-near 220s linear infinite, twinkle 7s ease-in-out infinite alternate;
}
@keyframes drift-far  { to { transform: translate3d(0, -__FAR_TILE__px, 0); } }
@keyframes drift-near { to { transform: translate3d(0, -__NEAR_TILE__px, 0); } }
@keyframes twinkle    { from { opacity: 0.55; } to { opacity: 1; } }

div[data-testid="stElementContainer"]:has(.fx), .element-container:has(.fx) {
  position: absolute; height: 0; margin: 0; overflow: visible;
}
.fx > * { pointer-events: none; }
.limb {
  position: fixed; z-index: -1; left: 50%; width: 190vw; height: 190vw; border-radius: 50%;
  bottom: calc(-190vw + 11vh); transform: translateX(-50%);
  background: radial-gradient(circle at 50% 0%, #0a1226 0%, #050812 45%, #04060b 70%);
  box-shadow:
    0 -1px 0 rgba(190, 220, 255, 0.38),
    0 -8px 40px rgba(110, 168, 255, 0.28),
    0 -30px 110px rgba(70, 120, 255, 0.18),
    inset 0 10px 50px rgba(140, 190, 255, 0.16);
}

/* ============ page chrome ============ */
[data-testid="stAppViewContainer"] { z-index: 1; background: transparent; }
[data-testid="stMain"] { background: transparent; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stDecoration"], footer { display: none !important; }
[data-testid="stSidebar"] {
  background: rgba(5, 8, 15, 0.82); backdrop-filter: blur(16px); border-right: 1px solid var(--line);
}
[data-testid="stSidebarHeader"]::before {
  content: "COSMOS"; font: 600 0.92rem/1 var(--display); letter-spacing: 0.36em; color: #ffffff; padding-left: 0.5rem;
}
[data-testid="stMainBlockContainer"] { max-width: 1240px !important; margin: 0 auto; padding: 4.2rem 2.4rem 6rem !important; }

/* ============ type ============ */
p, li, label, input, textarea, button, summary, [role="tab"], [data-testid="stCaptionContainer"] { font-family: var(--body); }
.eyebrow { font: 600 0.74rem/1 var(--body); letter-spacing: 0.22em; text-transform: uppercase; color: var(--accent); margin: 0 0 0.9rem; }
h1 {
  font-family: var(--display) !important; font-weight: 700 !important; color: #ffffff !important;
  font-size: clamp(2.1rem, 4.2vw, 3.4rem) !important; letter-spacing: -0.035em !important; line-height: 1.04 !important;
  padding: 0 0 0.5rem !important;
}
h2, h3 {
  font-family: var(--display) !important; font-weight: 600 !important; color: #ffffff !important;
  font-size: clamp(1.25rem, 2vw, 1.65rem) !important; letter-spacing: -0.02em !important; line-height: 1.2 !important;
}
h4 { font: 600 0.76rem/1.2 var(--body) !important; letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted) !important; }
[data-testid="stCaptionContainer"] { color: var(--muted) !important; }

/* ============ widgets ============ */
[data-testid="stMetric"] {
  background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 0.95rem 1.05rem;
  transition: border-color 0.2s ease, background 0.2s ease, transform 0.2s ease;
}
[data-testid="stMetric"]:hover { border-color: var(--line-2); background: var(--surface-2); transform: translateY(-2px); }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p {
  font: 500 0.72rem/1.2 var(--body) !important; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted) !important;
}
[data-testid="stMetricValue"], [data-testid="stMetricValue"] > div {
  font-family: var(--display) !important; font-weight: 600 !important; color: #ffffff !important;
  font-size: clamp(1.25rem, 1.6vw, 1.8rem) !important; letter-spacing: -0.02em; line-height: 1.15 !important;
  font-variant-numeric: tabular-nums;
}
[data-testid="stMetricValue"] * { white-space: normal !important; overflow: visible !important; text-overflow: clip !important; overflow-wrap: anywhere; }

[class*="st-key-card"] {
  background: rgba(10, 15, 26, 0.93); border-color: var(--line) !important; border-radius: 16px !important;
  transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}
[class*="st-key-card"]:hover {
  transform: translateY(-4px); border-color: var(--line-2) !important; background: rgba(15, 22, 38, 0.96);
  box-shadow: 0 22px 60px rgba(0, 0, 0, 0.5);
}

[data-testid="stButton"] button, [data-testid="stLinkButton"] a {
  background: var(--surface) !important; border: 1px solid rgba(255, 255, 255, 0.16) !important; border-radius: 10px !important;
  color: #e8edf7 !important; font-weight: 500 !important; min-height: 2.45rem; height: auto;
  transition: background 0.2s ease, border-color 0.2s ease, transform 0.2s ease;
}
[data-testid="stButton"] button p, [data-testid="stLinkButton"] a p {
  white-space: normal !important; overflow: visible !important; text-overflow: clip !important; line-height: 1.2 !important;
  font-size: 0.9rem !important;
}
[data-testid="stButton"] button:hover, [data-testid="stLinkButton"] a:hover {
  background: var(--surface-2) !important; border-color: rgba(255, 255, 255, 0.34) !important; color: #ffffff !important;
}
[data-testid="stButton"] button:disabled { opacity: 0.4; }
[data-testid="stBaseButton-primary"] { background: var(--accent) !important; border-color: var(--accent) !important; color: #04060b !important; }

[data-testid="stSelectbox"] [role="group"], [data-testid="stTextInputRootElement"], [data-testid="stNumberInputContainer"] {
  background: var(--surface) !important; border: 1px solid var(--line) !important; border-radius: 10px !important;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
[data-testid="stSelectbox"] [role="group"]:hover { border-color: var(--line-2) !important; }
[data-testid="stSelectbox"] [role="group"]:focus-within, [data-testid="stTextInputRootElement"]:focus-within,
[data-testid="stNumberInputContainer"]:focus-within { border-color: var(--accent) !important; box-shadow: 0 0 0 3px rgba(110, 168, 255, 0.18); }
[data-testid="stWidgetLabel"] p { font: 500 0.78rem/1.2 var(--body) !important; letter-spacing: 0.06em; color: var(--muted) !important; }

[role="tablist"] { border-bottom: 1px solid var(--line); gap: 0.4rem; }
[data-testid="stTab"] { padding: 0.55rem 0.9rem !important; transition: color 0.2s ease; }
[data-testid="stTab"] p { font: 500 0.95rem/1.2 var(--body) !important; color: var(--muted); }
[data-testid="stTab"]:hover p, [data-testid="stTab"][aria-selected="true"] p { color: #ffffff; }

[data-testid="stSidebarNavLink"] { border-radius: 10px !important; font-weight: 500; transition: background 0.2s ease; }
[data-testid="stSidebarNavLink"]:hover { background: rgba(255, 255, 255, 0.06) !important; }
[data-testid="stSidebarNavLink"][aria-current="page"] { background: rgba(110, 168, 255, 0.14) !important; }

[data-testid="stImage"] img { border-radius: 10px; transition: transform 0.4s ease; }
[data-testid="stImage"] img:hover { transform: scale(1.02); }
/* uniform grid thumbnails: crop to one shape so card rows line up */
[class*="st-key-card_img"] [data-testid="stImage"] img, [class*="st-key-card_rel"] [data-testid="stImage"] img {
  width: 100%; aspect-ratio: 4 / 3; object-fit: cover;
}
[class*="st-key-card_person"] [data-testid="stImage"] img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; object-position: top; }
[data-testid="stDeckGlJsonChart"], [data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 14px; overflow: hidden; }
[data-testid="stExpander"] details { border: 1px solid var(--line) !important; border-radius: 12px !important; background: var(--surface); }
[data-testid="stExpander"] summary p { font-weight: 500; }
[data-testid="stAlert"] { border-radius: 12px; }
hr { border-color: var(--line) !important; }
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.16); border-radius: 6px; }
::-webkit-scrollbar-track { background: transparent; }

/* ============ custom blocks ============ */
.facts { margin: 0.2rem 0 0.6rem; font-family: var(--body); }
.fact { display: flex; justify-content: space-between; gap: 1rem; padding: 0.5rem 0; border-bottom: 1px solid var(--line); font-size: 0.86rem; }
.fact:last-child { border-bottom: 0; }
.fact span:first-child { color: var(--muted); }
.fact span:last-child { color: #e8edf7; font-weight: 500; text-align: right; }
.avatar {
  aspect-ratio: 4 / 5; display: flex; align-items: center; justify-content: center; border-radius: 10px;
  font: 600 3rem/1 var(--display); letter-spacing: 0.04em; color: rgba(255, 255, 255, 0.82);
  background: radial-gradient(circle at 30% 20%, rgba(110, 168, 255, 0.28), rgba(110, 168, 255, 0.04) 60%), var(--surface);
  border: 1px solid var(--line);
}
"""

MOTION_CSS = """
/* ============ motion: entrances, shimmer, shooting stars ============ */
@keyframes rise   { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@keyframes shine  { from { background-position: 120% 0; } to { background-position: -120% 0; } }
@keyframes pulse  { 0% { box-shadow: 0 0 0 0 rgba(255, 90, 90, 0.7); } 70%, 100% { box-shadow: 0 0 0 9px rgba(255, 90, 90, 0); } }
@keyframes blink  { 50% { opacity: 0.35; } }

h1 {
  background: linear-gradient(100deg, #ffffff 0%, #ffffff 42%, #a9c9ff 50%, #ffffff 58%, #ffffff 100%);
  background-size: 260% 100%; -webkit-background-clip: text; background-clip: text;
  -webkit-text-fill-color: transparent; animation: rise 0.7s ease both, shine 9s linear 1s infinite;
}
.eyebrow { animation: rise 0.6s ease both; display: flex; align-items: center; gap: 0.6rem; }
.eyebrow::before {
  content: ""; width: 7px; height: 7px; border-radius: 50%; background: var(--accent);
  box-shadow: 0 0 10px var(--accent); animation: blink 2.4s ease-in-out infinite;
}

[data-testid="stMetric"], [class*="st-key-card"], [data-testid="stDeckGlJsonChart"],
[data-testid="stExpander"], [data-testid="stImage"], [data-testid="stVegaLiteChart"], .hero {
  animation: rise 0.7s cubic-bezier(.2, .7, .2, 1) both;
}
[data-testid="stColumn"]:nth-child(2) [data-testid="stMetric"], [data-testid="stColumn"]:nth-child(2) [class*="st-key-card"] { animation-delay: 0.07s; }
[data-testid="stColumn"]:nth-child(3) [data-testid="stMetric"], [data-testid="stColumn"]:nth-child(3) [class*="st-key-card"] { animation-delay: 0.14s; }
[data-testid="stColumn"]:nth-child(4) [data-testid="stMetric"], [data-testid="stColumn"]:nth-child(4) [class*="st-key-card"] { animation-delay: 0.21s; }
[data-testid="stColumn"]:nth-child(5) [data-testid="stMetric"] { animation-delay: 0.28s; }

/* a soft light sweep across metric tiles on hover */
[data-testid="stMetric"] { position: relative; overflow: hidden; }
[data-testid="stMetric"]::after {
  content: ""; position: absolute; inset: 0; pointer-events: none; transform: translateX(-120%);
  background: linear-gradient(105deg, transparent 30%, rgba(160, 200, 255, 0.10) 50%, transparent 70%);
  transition: transform 0.9s ease;
}
[data-testid="stMetric"]:hover::after { transform: translateX(120%); }

.shoot {
  position: fixed; z-index: 0; height: 1.5px; width: 150px; border-radius: 2px; opacity: 0; pointer-events: none;
  background: linear-gradient(90deg, transparent, rgba(200, 225, 255, 0.9));
  filter: drop-shadow(0 0 4px rgba(170, 205, 255, 0.9));
}
.shoot.s1 { top: 12vh; left: 8vw;  animation: shoot 13s ease-in 4s infinite; }
.shoot.s2 { top: 30vh; left: 55vw; animation: shoot 17s ease-in 11s infinite; }
@keyframes shoot {
  0%   { opacity: 0; transform: rotate(24deg) translateX(0); }
  1%   { opacity: 1; }
  6%   { opacity: 0; transform: rotate(24deg) translateX(520px); }
  100% { opacity: 0; transform: rotate(24deg) translateX(520px); }
}

/* ============ hero banners ============ */
.hero {
  position: relative; overflow: hidden; border: 1px solid var(--line); border-radius: 20px;
  margin: 0.3rem 0 1.4rem; min-height: 250px; display: flex; align-items: center; flex-wrap: wrap;
}
.hero-copy { position: relative; z-index: 3; flex: 1 1 320px; padding: 1.8rem 2rem; }
.hero-copy h3 { margin: 0.8rem 0 0.4rem !important; padding: 0 !important; }
.hero-copy p { color: #c9d3e3; margin: 0; max-width: 34rem; line-height: 1.55; }
.hero-chips { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 1rem; }
.hero-chips span {
  font: 500 0.78rem/1 var(--body); color: #dfe8f7; padding: 0.45rem 0.7rem; border-radius: 999px;
  background: rgba(255, 255, 255, 0.06); border: 1px solid var(--line);
}
.live-pill {
  display: inline-flex; align-items: center; gap: 0.5rem; font: 600 0.7rem/1 var(--body); letter-spacing: 0.2em;
  color: #ffd9d9; padding: 0.4rem 0.7rem; border-radius: 999px; background: rgba(255, 70, 70, 0.12);
  border: 1px solid rgba(255, 90, 90, 0.35);
}
.live-pill i { width: 7px; height: 7px; border-radius: 50%; background: #ff5a5a; animation: pulse 1.8s ease-out infinite; }

/* ---- ISS: a turning Earth with the station on a tilted orbit ---- */
.hero-iss { background: radial-gradient(600px 300px at 78% 50%, rgba(70, 120, 255, 0.16), transparent 70%), rgba(6, 10, 20, 0.78); }
.orbit-scene { flex: 0 0 320px; height: 280px; display: flex; align-items: center; justify-content: center; perspective: 900px; margin: 0 auto; }
.orbit-3d { position: relative; width: 270px; height: 270px; transform-style: preserve-3d; }
.earth {
  position: absolute; inset: 62px; border-radius: 50%;
  background:
    radial-gradient(circle at 34% 30%, rgba(255, 255, 255, 0.28), transparent 42%),
    radial-gradient(14% 18% at 20% 40%, #2f8f6b 60%, transparent 62%),
    radial-gradient(10% 22% at 46% 62%, #3c9a6a 60%, transparent 62%),
    radial-gradient(18% 12% at 70% 34%, #357f5c 60%, transparent 62%),
    radial-gradient(8% 10% at 88% 70%, #46a473 60%, transparent 62%),
    linear-gradient(#1b4fa8, #123a86);
  background-size: 100% 100%, 200% 100%, 200% 100%, 200% 100%, 200% 100%, 100% 100%;
  box-shadow: 0 0 0 1px rgba(160, 200, 255, 0.25), 0 0 40px rgba(90, 150, 255, 0.55), inset -26px -14px 40px rgba(0, 0, 0, 0.75);
  animation: spin-earth 24s linear infinite;
}
@keyframes spin-earth { to { background-position: 0 0, -200% 0, -200% 0, -200% 0, -200% 0, 0 0; } }
.ring { position: absolute; inset: 0; border-radius: 50%; transform-style: preserve-3d; transform: rotateZ(-20deg) rotateX(72deg);
        border: 1px dashed rgba(150, 190, 255, 0.35); }
.arm { position: absolute; inset: 0; transform-style: preserve-3d; animation: orbit 12s linear infinite; }
.trail {
  position: absolute; inset: -1px; border-radius: 50%;
  background: conic-gradient(from 0deg, transparent 0 290deg, rgba(255, 165, 60, 0.85) 360deg);
  -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px));
          mask: radial-gradient(farthest-side, transparent calc(100% - 3px), #000 calc(100% - 2px));
}
.sat {
  position: absolute; top: -7px; left: calc(50% - 7px); width: 14px; height: 14px; border-radius: 50%;
  background: #fff; transform: rotateX(-72deg);
  box-shadow: 0 0 8px #fff, 0 0 18px rgba(255, 165, 60, 0.9), 0 0 34px rgba(255, 120, 60, 0.6);
}
@keyframes orbit { to { transform: rotate(360deg); } }

/* ---- Aurora: drifting curtains of light over a dark ridge ---- */
.hero-aurora { min-height: 290px; background: linear-gradient(180deg, #02040a 0%, #061224 70%, #0a1a2c 100%); }
.hero-aurora .sky {
  position: absolute; inset: 0; opacity: 0.8; animation: twinkle 5s ease-in-out infinite alternate;
  background-image:
    radial-gradient(1.4px 1.4px at 8% 18%, #fff 50%, transparent), radial-gradient(1px 1px at 22% 8%, #dfe9ff 50%, transparent),
    radial-gradient(1.2px 1.2px at 37% 26%, #fff 50%, transparent), radial-gradient(1px 1px at 55% 12%, #fff 50%, transparent),
    radial-gradient(1.6px 1.6px at 68% 30%, #e9f1ff 50%, transparent), radial-gradient(1px 1px at 81% 9%, #fff 50%, transparent),
    radial-gradient(1.3px 1.3px at 93% 22%, #fff 50%, transparent), radial-gradient(1px 1px at 47% 40%, #fff 50%, transparent);
}
.curtain {
  position: absolute; top: -25%; height: 105%; width: 60%; mix-blend-mode: screen; filter: blur(7px);
  opacity: var(--glow, 0.8); transform-origin: 50% 0;
  background:
    repeating-linear-gradient(90deg, transparent 0 7px, rgba(255, 255, 255, 0.22) 9px, transparent 13px),
    linear-gradient(180deg, transparent 0%, rgba(190, 80, 255, 0.55) 22%, rgba(60, 255, 170, 0.85) 55%, rgba(60, 255, 170, 0) 92%);
  -webkit-mask: radial-gradient(70% 90% at 50% 40%, #000 35%, transparent 75%);
          mask: radial-gradient(70% 90% at 50% 40%, #000 35%, transparent 75%);
  animation: sway var(--speed, 10s) ease-in-out infinite alternate, rays 6s linear infinite;
}
.curtain.c1 { left: -8%; }
.curtain.c2 { left: 26%; width: 55%; animation-delay: -3s, -2s; filter: blur(9px) hue-rotate(-25deg); }
.curtain.c3 { left: 56%; width: 52%; animation-delay: -6s, -4s; filter: blur(8px) hue-rotate(20deg); opacity: calc(var(--glow, 0.8) * 0.8); }
@keyframes sway {
  0%   { transform: translateX(-5%) skewX(-14deg) scaleY(0.92); }
  50%  { transform: translateX(3%)  skewX(6deg)   scaleY(1.08); }
  100% { transform: translateX(7%)  skewX(14deg)  scaleY(0.98); }
}
@keyframes rays { to { background-position: 130px 0, 0 0; } }
.ridge { position: absolute; left: 0; bottom: 0; width: 100%; height: 34%; z-index: 2; }
.hero-aurora .hero-copy { align-self: flex-end; }
.hero-aurora .hero-copy p { text-shadow: 0 1px 12px rgba(0, 0, 0, 0.9); }

@media (max-width: 640px) {
  .orbit-scene { flex-basis: 100%; height: 250px; }
  .hero-copy { padding: 1.4rem 1.2rem; }
}
"""

STILL = """
.stApp::before, .stApp::after { animation: none !important; }
.stApp *, .stApp *::before, .stApp *::after, .shoot { animation: none !important; transition: none !important; }
.shoot { display: none; }
"""

FX_HTML = '<div class="fx"><div class="limb"></div><span class="shoot s1"></span><span class="shoot s2"></span></div>'


def build_css(animate: bool = True, font_import: str | None = None) -> str:
    far = _stars(11, 85, (1.0, 1.5), FAR_TILE, (0.25, 0.60), [(255, 255, 255), (205, 222, 255)])
    near = _stars(23, 14, (1.6, 2.4), NEAR_TILE, (0.45, 0.85), [(255, 255, 255), (190, 212, 255), (255, 236, 205)])
    css = (CSS.replace("__FAR__", far).replace("__NEAR__", near)
           .replace("__FAR_TILE__", str(FAR_TILE)).replace("__NEAR_TILE__", str(NEAR_TILE)))
    reduced = f"@media (prefers-reduced-motion: reduce) {{ {STILL} }}"      # respect the visitor's OS setting
    return (font_import or FONT_IMPORT) + css + MOTION_CSS + (reduced if animate else STILL)


def apply_theme(animate: bool = ANIMATE) -> None:
    """Call once at the top of main.py, before st.navigation(...).run()."""
    st.markdown(f"<style>{build_css(animate)}</style>{FX_HTML}", unsafe_allow_html=True)


def eyebrow(text: str) -> None:
    """Small accent label above a page title."""
    st.markdown(f'<div class="eyebrow">{html.escape(text)}</div>', unsafe_allow_html=True)


def _hero(cls: str, copy_html: str, art_html: str, style: str = "") -> None:
    # One line, no indentation: Markdown would otherwise treat indented HTML as a code block.
    st.markdown(f'<div class="hero {cls}"{style}>{art_html}<div class="hero-copy">{copy_html}</div></div>',
                unsafe_allow_html=True)


LIVE_PILL = '<span class="live-pill"><i></i>LIVE</span>'


def iss_hero() -> None:
    """Animated banner: a turning Earth with the ISS racing round a tilted orbit."""
    chips = "".join(f"<span>{c}</span>" for c in ("~92 min per lap", "~28,000 km/h", "16 sunrises a day", "~420 km up"))
    copy = (f"{LIVE_PILL}<h3>Orbiting Earth right now</h3>"
            "<p>The International Space Station circles the planet every hour and a half. "
            "Watch where it is, where it's heading, and whether it will pass over you.</p>"
            f'<div class="hero-chips">{chips}</div>')
    art = ('<div class="orbit-scene"><div class="orbit-3d"><div class="earth"></div>'
           '<div class="ring"><div class="arm"><div class="trail"></div><div class="sat"></div></div></div>'
           '</div></div>')
    # the art goes after the copy so it sits on the right on wide screens
    st.markdown(f'<div class="hero hero-iss"><div class="hero-copy">{copy}</div>{art}</div>', unsafe_allow_html=True)


RIDGE = ('<svg class="ridge" viewBox="0 0 1200 120" preserveAspectRatio="none"><path fill="#03060c" '
         'd="M0,120 L0,80 L80,58 L150,74 L240,34 L320,66 L410,46 L500,84 L600,42 L690,70 L790,28 L880,62 '
         'L980,48 L1070,76 L1140,54 L1200,66 L1200,120 Z"/></svg>')


def aurora_hero(kp: float | None, level: str = "") -> None:
    """Animated aurora curtains. A higher Kp makes them brighter and faster."""
    strength = 0.5 if kp is None else min(1.0, max(0.0, kp / 7))
    glow, speed = 0.6 + 0.4 * strength, 13 - 6 * strength
    head = f"Kp {kp:.1f} · {html.escape(level)}" if kp is not None else "The northern lights, live"
    copy = (f"{LIVE_PILL}<h3>{head}</h3>"
            "<p>The brighter and faster these curtains move, the more stirred-up Earth's magnetic field is right now.</p>")
    art = f'<div class="sky"></div><div class="curtain c1"></div><div class="curtain c2"></div><div class="curtain c3"></div>{RIDGE}'
    _hero("hero-aurora", copy, art, f' style="--glow:{glow:.2f};--speed:{speed:.1f}s"')


def facts_html(rows: list[tuple[str, str]]) -> str:
    """Spec-sheet rows (label left, value right). Values are escaped, so API text can't inject markup."""
    body = "".join(f'<div class="fact"><span>{html.escape(k)}</span><span>{html.escape(v)}</span></div>' for k, v in rows if v)
    return f'<div class="facts">{body}</div>'