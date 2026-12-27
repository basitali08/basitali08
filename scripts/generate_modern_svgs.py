"""Generate modern 2026 GSAP-style animated SVGs for basitali08's GitHub profile README.

GitHub sanitizes <script> tags in README.md, so real JS/GSAP cannot run.
These SVGs recreate GSAP-grade motion (expo-out & elastic-spring cubic-beziers,
staggered reveals, orbiting nodes, travelling data packets, glowing scan beams)
using pure CSS @keyframes + SMIL animations that play natively on GitHub.

Usage:
    python scripts/generate_modern_svgs.py
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"


def window_chrome(w: int, h: int, title: str, border_color: str = "#1f6feb") -> str:
    return f"""
  <rect width="{w}" height="{h}" rx="14" fill="url(#bgGrad)"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="13.5" fill="none" stroke="{border_color}" stroke-width="1.2" stroke-opacity="0.45"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="13.5" fill="none" stroke="url(#borderShimmer)" stroke-width="1.5" stroke-dasharray="160 {2 * (w + h)}" class="border-trace"/>
  <line x1="0" y1="34" x2="{w}" y2="34" stroke="#30363d" stroke-opacity="0.65"/>
  <circle cx="20" cy="17" r="5" fill="#ff5f56"/>
  <circle cx="36" cy="17" r="5" fill="#ffbd2e"/>
  <circle cx="52" cy="17" r="5" fill="#27c93f"/>
  <text x="{w / 2}" y="21" fill="#7d8590" font-family="{FONT}" font-size="11.5" text-anchor="middle">{title}</text>
"""


def build_hero_banner() -> str:
    w, h = 860, 148
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b111d"/>
      <stop offset="50%" stop-color="#0d1424"/>
      <stop offset="100%" stop-color="#090d14"/>
    </linearGradient>
    <linearGradient id="borderShimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#00f5ff" stop-opacity="0"/>
      <stop offset="40%" stop-color="#38bdf8" stop-opacity="0.9"/>
      <stop offset="65%" stop-color="#a855f7" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#22c55e" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="45%" stop-color="#a78bfa"/>
      <stop offset="85%" stop-color="#34d399"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <radialGradient id="orbA" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#2563eb" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#2563eb" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbB" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#9333ea" stop-opacity="0.26"/>
      <stop offset="100%" stop-color="#9333ea" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="orbC" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#10b981" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#10b981" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cardClip"><rect width="{w}" height="{h}" rx="14"/></clipPath>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.8" fill="#3b82f6" fill-opacity="0.18"/>
    </pattern>
  </defs>
  <style>
    .border-trace {{
      animation: trace 6s linear infinite;
    }}
    @keyframes trace {{
      from {{ stroke-dashoffset: 0; }}
      to {{ stroke-dashoffset: -{2 * (w + h)}; }}
    }}
    .orb1 {{ animation: float1 9s ease-in-out infinite alternate; }}
    .orb2 {{ animation: float2 11s ease-in-out infinite alternate; }}
    .orb3 {{ animation: float3 8s ease-in-out infinite alternate; }}
    @keyframes float1 {{ from {{ transform: translate(0, 0); }} to {{ transform: translate(90px, 18px); }} }}
    @keyframes float2 {{ from {{ transform: translate(0, 0); }} to {{ transform: translate(-80px, -14px); }} }}
    @keyframes float3 {{ from {{ transform: translate(0, 0); }} to {{ transform: translate(50px, -20px); }} }}

    .pulse-dot {{ animation: pulse 1.8s ease-in-out infinite; }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.45; transform: scale(0.85); }}
    }}
    .role {{
      opacity: 0;
      transform: translateY(18px);
      animation: cycle 12s cubic-bezier(0.16, 1, 0.3, 1) infinite;
    }}
    .r1 {{ animation-delay: 0s; }}
    .r2 {{ animation-delay: 3s; }}
    .r3 {{ animation-delay: 6s; }}
    .r4 {{ animation-delay: 9s; }}
    @keyframes cycle {{
      0%   {{ opacity: 0; transform: translateY(16px); }}
      5%   {{ opacity: 1; transform: translateY(0); }}
      22%  {{ opacity: 1; transform: translateY(0); }}
      26%  {{ opacity: 0; transform: translateY(-14px); }}
      100% {{ opacity: 0; transform: translateY(-14px); }}
    }}
    .sub-in {{
      opacity: 0;
      animation: fadeUp 0.9s cubic-bezier(0.16, 1, 0.3, 1) 0.25s forwards;
    }}
    @keyframes fadeUp {{
      from {{ opacity: 0; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    .pill {{
      animation: pillGlow 4s ease-in-out infinite alternate;
    }}
    @keyframes pillGlow {{
      from {{ stroke-opacity: 0.35; }}
      to {{ stroke-opacity: 0.85; }}
    }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect width="{w}" height="{h}" fill="url(#bgGrad)"/>
    <rect width="{w}" height="{h}" fill="url(#dots)"/>
    <ellipse class="orb1" cx="180" cy="80" rx="220" ry="110" fill="url(#orbA)"/>
    <ellipse class="orb2" cx="680" cy="70" rx="210" ry="100" fill="url(#orbB)"/>
    <ellipse class="orb3" cx="440" cy="130" rx="190" ry="80" fill="url(#orbC)"/>
  </g>

  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="13.5" fill="none" stroke="#1f6feb" stroke-width="1" stroke-opacity="0.4"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="13.5" fill="none" stroke="url(#borderShimmer)" stroke-width="1.8" stroke-dasharray="220 {2 * (w + h)}" class="border-trace"/>

  <!-- Status pill -->
  <g transform="translate({w / 2 - 102}, 18)">
    <rect width="204" height="24" rx="12" fill="#0d1b2a" stroke="#10b981" stroke-width="1" class="pill"/>
    <circle cx="16" cy="12" r="3.5" fill="#10b981" class="pulse-dot"/>
    <text x="108" y="16" fill="#6ee7b7" font-family="{FONT}" font-size="10.5" font-weight="600" text-anchor="middle" letter-spacing="1.2">AVAILABLE · AI &amp; FULL STACK</text>
  </g>

  <!-- Animated cycling role headline -->
  <g text-anchor="middle" font-family="{SANS}" font-weight="800" font-size="33" letter-spacing="-0.5">
    <text x="{w / 2}" y="86" fill="url(#titleGrad)" class="role r1">AGENTIC AI ENGINEER</text>
    <text x="{w / 2}" y="86" fill="url(#titleGrad)" class="role r2">LANGGRAPH MULTI-AGENT ARCHITECT</text>
    <text x="{w / 2}" y="86" fill="url(#titleGrad)" class="role r3">FASTAPI &amp; HYBRID RAG BUILDER</text>
    <text x="{w / 2}" y="86" fill="url(#titleGrad)" class="role r4">ML &amp; DEEP LEARNING DEVELOPER</text>
  </g>

  <!-- Subtitle -->
  <text x="{w / 2}" y="114" fill="#94a3b8" font-family="{FONT}" font-size="12.5" text-anchor="middle" class="sub-in">
    Designing autonomous multi-agent systems with <tspan fill="#38bdf8">Python</tspan> · <tspan fill="#a78bfa">LangGraph</tspan> · <tspan fill="#2dd4bf">FastAPI</tspan> · <tspan fill="#fbbf24">PyTorch</tspan> · <tspan fill="#34d399">Next.js + GSAP</tspan>
  </text>

  <!-- Bottom animated progress bar -->
  <rect x="260" y="129" width="340" height="3" rx="1.5" fill="#1e293b"/>
  <rect x="260" y="129" width="0" height="3" rx="1.5" fill="url(#titleGrad)">
    <animate attributeName="width" values="0;340;340;0" keyTimes="0;0.78;0.92;1" dur="3s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


# ---- BIG Crisp Vector Icons (centered around 0,0, roughly 52x52px) ----

def icon_python() -> str:
    return """
    <g transform="scale(1.05)">
      <path d="M-2,-23 C-14,-23 -15,-16 -15,-11 L-15,-5 L1,-5 L1,-2 L-19,-2 C-24,-2 -27,2 -27,10 C-27,18 -24,22 -18,22 L-13,22 L-13,15 C-13,8 -8,3 -1,3 L13,3 C17,3 20,0 20,-4 L20,-13 C20,-19 14,-23 2,-23 Z" fill="#3776ab"/>
      <path d="M2,23 C14,23 15,16 15,11 L15,5 L-1,5 L-1,2 L19,2 C24,2 27,-2 27,-10 C27,-18 24,-22 18,-22 L13,-22 L13,-15 C13,-8 8,-3 1,-3 L-13,-3 C-17,-3 -20,0 -20,4 L-20,13 C-20,19 -14,23 -2,23 Z" fill="#ffd43b" opacity="0.96"/>
      <circle cx="-7" cy="-14" r="2.6" fill="#0b111d"/>
      <circle cx="7" cy="14" r="2.6" fill="#0b111d"/>
    </g>"""


def icon_agentic() -> str:
    return """
    <g>
      <circle cx="0" cy="0" r="21" fill="none" stroke="#a855f7" stroke-width="1.3" stroke-dasharray="4 4" opacity="0.7">
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="12s" repeatCount="indefinite"/>
      </circle>
      <circle cx="0" cy="0" r="10" fill="#581c87" stroke="#c084fc" stroke-width="2"/>
      <circle cx="0" cy="0" r="4" fill="#f0abfc" class="icon-pulse"/>
      <!-- orbiting agent satellites -->
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/>
        <circle cx="0" cy="-21" r="4.2" fill="#38bdf8"/>
        <circle cx="18" cy="11" r="4.2" fill="#34d399"/>
        <circle cx="-18" cy="11" r="4.2" fill="#fbbf24"/>
      </g>
    </g>"""


def icon_langgraph() -> str:
    return """
    <g>
      <path d="M-16,-12 C-2,-16 4,-16 16,-12" fill="none" stroke="#38bdf8" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M16,-12 C22,0 14,12 0,16" fill="none" stroke="#a855f7" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M0,16 C-14,12 -22,0 -16,-12" fill="none" stroke="#22c55e" stroke-width="2.2" stroke-linecap="round"/>
      <circle cx="-16" cy="-12" r="7" fill="#0c2a40" stroke="#38bdf8" stroke-width="2.2"/>
      <circle cx="16" cy="-12" r="7" fill="#2e1065" stroke="#c084fc" stroke-width="2.2"/>
      <circle cx="0" cy="16" r="7" fill="#052e16" stroke="#4ade80" stroke-width="2.2"/>
      <circle r="3" fill="#ffffff">
        <animateMotion dur="2.8s" repeatCount="indefinite" path="M-16,-12 C-2,-16 4,-16 16,-12 C22,0 14,12 0,16 C-14,12 -22,0 -16,-12"/>
      </circle>
    </g>"""


def icon_fastapi() -> str:
    return """
    <g>
      <circle cx="0" cy="0" r="22" fill="#009688"/>
      <circle cx="0" cy="0" r="22" fill="none" stroke="#5eead4" stroke-width="1.5" opacity="0.6">
        <animate attributeName="r" values="22;27;22" dur="2.4s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0.7;0;0.7" dur="2.4s" repeatCount="indefinite"/>
      </circle>
      <polygon points="3,-14 -11,3 -1,3 -4,14 11,-3 1,-3" fill="#0b111d"/>
    </g>"""


def icon_ml() -> str:
    return """
    <g>
      <!-- edges -->
      <g stroke="#3b82f6" stroke-width="1.6" stroke-opacity="0.7">
        <line x1="-18" y1="-12" x2="0" y2="-16"/><line x1="-18" y1="-12" x2="0" y2="0"/><line x1="-18" y1="-12" x2="0" y2="16"/>
        <line x1="-18" y1="12" x2="0" y2="-16"/><line x1="-18" y1="12" x2="0" y2="0"/><line x1="-18" y1="12" x2="0" y2="16"/>
        <line x1="0" y1="-16" x2="18" y2="-6"/><line x1="0" y1="0" x2="18" y2="-6"/><line x1="0" y1="16" x2="18" y2="6"/>
        <line x1="0" y1="0" x2="18" y2="6"/>
      </g>
      <!-- input -->
      <circle cx="-18" cy="-12" r="4.8" fill="#60a5fa"/>
      <circle cx="-18" cy="12" r="4.8" fill="#60a5fa"/>
      <!-- hidden -->
      <circle cx="0" cy="-16" r="4.8" fill="#a78bfa" class="icon-pulse"/>
      <circle cx="0" cy="0" r="5.5" fill="#f472b6" class="icon-pulse2"/>
      <circle cx="0" cy="16" r="4.8" fill="#a78bfa" class="icon-pulse"/>
      <!-- output -->
      <circle cx="18" cy="-6" r="5.2" fill="#34d399"/>
      <circle cx="18" cy="6" r="5.2" fill="#34d399"/>
    </g>"""


def icon_rag() -> str:
    return """
    <g>
      <!-- vector db cylinder -->
      <ellipse cx="-8" cy="-12" rx="13" ry="5" fill="#0ea5e9"/>
      <path d="M-21,-12 L-21,12 C-21,15 -15,17 -8,17 C-1,17 5,15 5,12 L5,-12" fill="#0369a1" stroke="#38bdf8" stroke-width="1.4"/>
      <ellipse cx="-8" cy="-12" rx="13" ry="5" fill="#38bdf8"/>
      <path d="M-21,-3 C-21,0 -15,2 -8,2 C-1,2 5,0 5,-3" fill="none" stroke="#bae6fd" stroke-width="1.2" opacity="0.7"/>
      <path d="M-21,5 C-21,8 -15,10 -8,10 C-1,10 5,8 5,5" fill="none" stroke="#bae6fd" stroke-width="1.2" opacity="0.7"/>
      <!-- doc card + spark -->
      <rect x="8" y="-14" width="16" height="22" rx="3" fill="#1e293b" stroke="#34d399" stroke-width="1.8"/>
      <line x1="12" y1="-8" x2="20" y2="-8" stroke="#34d399" stroke-width="1.8" stroke-linecap="round"/>
      <line x1="12" y1="-3" x2="20" y2="-3" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round"/>
      <line x1="12" y1="2" x2="18" y2="2" stroke="#94a3b8" stroke-width="1.6" stroke-linecap="round"/>
      <circle cx="8" cy="-3" r="3" fill="#fef08a" class="icon-pulse"/>
    </g>"""


def icon_pytorch() -> str:
    return """
    <g>
      <path d="M7,-18 L14,-11 A16,16 0 1,1 -10,-11 L0,-21 L0,-14 L-6,-8 A10,10 0 1,0 9,-8 Z" fill="#ee4c2c"/>
      <circle cx="8" cy="-15" r="3.4" fill="#fb923c" class="icon-pulse"/>
    </g>"""


def icon_llm() -> str:
    return """
    <g>
      <rect x="-20" y="-16" width="40" height="32" rx="8" fill="#1e1b4b" stroke="#818cf8" stroke-width="2"/>
      <!-- sparkles -->
      <path d="M-5,-8 L-3,-2 L3,0 L-3,2 L-5,8 L-7,2 L-13,0 L-7,-2 Z" fill="#c4b5fd" class="icon-pulse"/>
      <path d="M9,-10 L10,-6 L14,-5 L10,-4 L9,0 L8,-4 L4,-5 L8,-6 Z" fill="#38bdf8" class="icon-pulse2"/>
      <circle cx="8" cy="7" r="2.6" fill="#34d399"/>
    </g>"""


def icon_typescript() -> str:
    return f"""
    <g>
      <rect x="-21" y="-21" width="42" height="42" rx="8" fill="#3178c6"/>
      <text x="1" y="13" fill="#ffffff" font-family="{SANS}" font-size="22" font-weight="800" text-anchor="middle" letter-spacing="-1">TS</text>
    </g>"""


def icon_react_next() -> str:
    return """
    <g>
      <circle cx="0" cy="0" r="4.5" fill="#61dafb"/>
      <g fill="none" stroke="#61dafb" stroke-width="2">
        <ellipse rx="22" ry="8.5" transform="rotate(0)"/>
        <ellipse rx="22" ry="8.5" transform="rotate(60)"/>
        <ellipse rx="22" ry="8.5" transform="rotate(120)"/>
        <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
      </g>
    </g>"""


def icon_gsap_3d() -> str:
    return """
    <g>
      <rect x="-22" y="-18" width="44" height="36" rx="8" fill="#052e16" stroke="#88ce02" stroke-width="1.8"/>
      <!-- bezier curve representing GSAP easing -->
      <path d="M-15,10 C-6,10 -6,-10 15,-10" fill="none" stroke="#a3e635" stroke-width="2.6" stroke-linecap="round"/>
      <circle r="4" fill="#fef08a">
        <animateMotion dur="2s" repeatCount="indefinite" keyPoints="0;1;0" keyTimes="0;0.5;1" calcMode="spline" keySplines="0.16 1 0.3 1; 0.7 0 0.84 0" path="M-15,10 C-6,10 -6,-10 15,-10"/>
      </circle>
    </g>"""


def icon_docker() -> str:
    return """
    <g>
      <!-- container blocks -->
      <g fill="#2496ed" stroke="#0b111d" stroke-width="1.2">
        <rect x="-18" y="-2" width="8" height="8" rx="1.5"/>
        <rect x="-9" y="-2" width="8" height="8" rx="1.5"/>
        <rect x="0" y="-2" width="8" height="8" rx="1.5"/>
        <rect x="-9" y="-11" width="8" height="8" rx="1.5"/>
        <rect x="0" y="-11" width="8" height="8" rx="1.5"/>
        <rect x="9" y="-2" width="8" height="8" rx="1.5"/>
      </g>
      <!-- whale base -->
      <path d="M-21,7 L19,7 C22,7 24,5 25,3 C26,7 23,14 14,17 C4,20 -11,20 -19,13 C-21,11 -22,9 -21,7 Z" fill="#38bdf8"/>
      <circle cx="13" cy="11" r="1.4" fill="#0b111d"/>
    </g>"""


def build_skills_matrix() -> str:
    w, h = 860, 466
    skills = [
        # (name, tag, color, pct, icon_svg)
        ("Python", "Core · Async · AI", "#3776ab", 96, icon_python()),
        ("Agentic AI", "Autonomous Loops", "#a855f7", 94, icon_agentic()),
        ("LangGraph", "Multi-Agent Flows", "#38bdf8", 93, icon_langgraph()),
        ("FastAPI", "High-Speed APIs", "#14b8a6", 92, icon_fastapi()),
        ("Machine Learning", "Models · Analytics", "#60a5fa", 90, icon_ml()),
        ("Hybrid RAG", "Vector + BM25", "#34d399", 91, icon_rag()),
        ("PyTorch / DL", "OptoNet · Neural", "#ee4c2c", 86, icon_pytorch()),
        ("LLMs / Ollama", "Local &amp; Cloud AI", "#818cf8", 92, icon_llm()),
        ("TypeScript", "Typed Systems", "#3178c6", 88, icon_typescript()),
        ("Next.js / React", "Full-Stack UI", "#61dafb", 89, icon_react_next()),
        ("GSAP / Three.js", "Motion &amp; 3D Web", "#88ce02", 87, icon_gsap_3d()),
        ("Docker / CI-CD", "Deploy · GitHub", "#2496ed", 84, icon_docker()),
    ]

    cols = 4
    card_w, card_h = 194, 122
    gap_x, gap_y = 14, 14
    start_x = (w - (cols * card_w + (cols - 1) * gap_x)) / 2
    start_y = 54

    cards_svg = []
    for i, (name, tag, color, pct, icon_svg) in enumerate(skills):
        col = i % cols
        row = i // cols
        x = start_x + col * (card_w + gap_x)
        y = start_y + row * (card_h + gap_y)
        delay = f"{0.06 * i:.2f}s"
        bar_w = int((card_w - 32) * (pct / 100))

        cards_svg.append(f"""
  <g class="skill-card" style="animation-delay:{delay}" transform="translate({x:.1f}, {y:.1f})">
    <rect width="{card_w}" height="{card_h}" rx="12" fill="#0f172a" fill-opacity="0.88" stroke="{color}" stroke-width="1" stroke-opacity="0.42"/>
    <rect x="0" y="0" width="{card_w}" height="3" rx="1.5" fill="{color}" opacity="0.85"/>
    <!-- Big icon stage -->
    <g transform="translate({card_w / 2:.1f}, 42)">
      <circle cx="0" cy="0" r="28" fill="{color}" fill-opacity="0.09"/>
      {icon_svg}
    </g>
    <text x="{card_w / 2:.1f}" y="86" fill="#f1f5f9" font-family="{SANS}" font-size="14" font-weight="700" text-anchor="middle">{name}</text>
    <text x="{card_w / 2:.1f}" y="101" fill="#94a3b8" font-family="{FONT}" font-size="10" text-anchor="middle">{tag}</text>
    <!-- Animated mastery bar -->
    <rect x="16" y="109" width="{card_w - 32}" height="4" rx="2" fill="#1e293b"/>
    <rect x="16" y="109" width="0" height="4" rx="2" fill="{color}">
      <animate attributeName="width" from="0" to="{bar_w}" begin="{0.25 + 0.06 * i:.2f}s" dur="0.9s" fill="freeze" calcMode="spline" keySplines="0.16 1 0.3 1"/>
    </rect>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0d1420"/>
      <stop offset="100%" stop-color="#080c12"/>
    </linearGradient>
    <linearGradient id="borderShimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#a855f7" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#22c55e" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .border-trace {{ animation: trace 9s linear infinite; }}
    @keyframes trace {{
      from {{ stroke-dashoffset: 0; }}
      to {{ stroke-dashoffset: -{2 * (w + h)}; }}
    }}
    .skill-card {{
      opacity: 0;
      animation: popIn 0.7s cubic-bezier(0.34, 1.56, 0.64, 1) forwards;
    }}
    @keyframes popIn {{
      from {{ opacity: 0; }}
      to {{ opacity: 1; }}
    }}
    .icon-pulse {{ animation: iPulse 2s ease-in-out infinite; }}
    .icon-pulse2 {{ animation: iPulse 2s ease-in-out 0.6s infinite; }}
    @keyframes iPulse {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.45; }}
    }}
  </style>
  {window_chrome(w, h, "basitali08@github: ~/core-stack --icons --animated")}
  {"".join(cards_svg)}
</svg>
"""


def build_agent_pipeline() -> str:
    w, h = 860, 212
    nodes = [
        (88, 104, "USER", "Query / Event", "#38bdf8"),
        (260, 104, "PLANNER", "LLM Intent", "#a855f7"),
        (432, 104, "AGENTS", "LangGraph", "#ec4899"),
        (604, 104, "RAG + TOOLS", "Hybrid Search", "#14b8a6"),
        (772, 104, "GUARDRAIL", "SSE Stream", "#22c55e"),
    ]
    nw, nh = 128, 66

    edges_svg = []
    for i in range(len(nodes) - 1):
        x1 = nodes[i][0] + nw / 2
        y1 = nodes[i][1]
        x2 = nodes[i + 1][0] - nw / 2
        y2 = nodes[i + 1][1]
        c = nodes[i][4]
        path = f"M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}"
        edges_svg.append(f"""
    <line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="#334155" stroke-width="2.5"/>
    <line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{c}" stroke-width="2.5" stroke-dasharray="8 8" class="dash-flow"/>
    <circle r="4" fill="{c}">
      <animateMotion dur="1.6s" begin="{i * 0.35:.2f}s" repeatCount="indefinite" path="{path}"/>
    </circle>""")

    feedback_path = "M772,137 C772,182 260,182 260,137"
    edges_svg.append(f"""
    <path d="{feedback_path}" fill="none" stroke="#475569" stroke-width="1.6" stroke-dasharray="6 6"/>
    <circle r="3.5" fill="#fbbf24">
      <animateMotion dur="3.8s" repeatCount="indefinite" path="{feedback_path}"/>
    </circle>
    <text x="516" y="188" fill="#94a3b8" font-family="{FONT}" font-size="10" text-anchor="middle">↺ supervisor validation &amp; self-correction feedback loop</text>
""")

    nodes_svg = []
    for i, (cx, cy, title, sub, color) in enumerate(nodes):
        x = cx - nw / 2
        y = cy - nh / 2
        nodes_svg.append(f"""
    <g class="node" style="animation-delay:{i * 0.12:.2f}s">
      <rect x="{x:.0f}" y="{y:.0f}" width="{nw}" height="{nh}" rx="12" fill="#0f172a" stroke="{color}" stroke-width="1.5" stroke-opacity="0.75"/>
      <circle cx="{x + 14:.0f}" cy="{y + 15:.0f}" r="3.5" fill="{color}" class="led" style="animation-delay:{i * 0.4:.2f}s"/>
      <text x="{cx}" y="{cy - 2}" fill="#f8fafc" font-family="{FONT}" font-size="12" font-weight="700" text-anchor="middle">{title}</text>
      <text x="{cx}" y="{cy + 16}" fill="#94a3b8" font-family="{FONT}" font-size="10" text-anchor="middle">{sub}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d1420"/>
      <stop offset="100%" stop-color="#080c12"/>
    </linearGradient>
    <linearGradient id="borderShimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#a855f7" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38bdf8" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#22c55e" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .border-trace {{ animation: trace 8s linear infinite; }}
    @keyframes trace {{
      from {{ stroke-dashoffset: 0; }}
      to {{ stroke-dashoffset: -{2 * (w + h)}; }}
    }}
    .dash-flow {{ animation: dash 1.2s linear infinite; }}
    @keyframes dash {{ to {{ stroke-dashoffset: -16; }} }}
    .led {{ animation: ledBlink 2s ease-in-out infinite; }}
    @keyframes ledBlink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.25; }}
    }}
    .node {{ opacity: 0; animation: fadeIn 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards; }}
    @keyframes fadeIn {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  </style>
  {window_chrome(w, h, "basitali08@github: ~/langgraph --multi-agent-architecture")}
  {"".join(edges_svg)}
  {"".join(nodes_svg)}
  <text x="{w - 22}" y="54" fill="#22c55e" font-family="{FONT}" font-size="10" text-anchor="end">● LIVE GRAPH</text>
</svg>
"""


def build_projects_showcase() -> str:
    w, h = 860, 294
    projects = [
        (
            "Health Buddy v7.1 / v8.01",
            "Agentic clinical decision-support system",
            "with grounded medical synthesis &amp; citations.",
            ["FastAPI", "LangGraph", "Hybrid RAG"],
            "#14b8a6",
            "🩺",
        ),
        (
            "SCHOOL-AI-SYSTEM",
            "Multi-agent education intelligence platform",
            "with LLM intent planning, SSE &amp; GSAP React UI.",
            ["LangGraph", "Pandas", "GSAP UI"],
            "#38bdf8",
            "📊",
        ),
        (
            "YT Pulse Radar AI",
            "Multi-agent viral niche detection engine with",
            "production blueprints &amp; 24/7 launch alerts.",
            ["Python", "LangGraph", "Automation"],
            "#a855f7",
            "📡",
        ),
        (
            "OptoNet &amp; Portfolio 2026",
            "Deep neural optogenetic benchmark + 3D web",
            "portfolio built with Three.js &amp; GSAP motion.",
            ["PyTorch", "Next.js 15", "Three.js"],
            "#fbbf24",
            "⚡",
        ),
    ]

    cw, ch = 404, 108
    gx, gy = 16, 16
    sx = (w - (2 * cw + gx)) / 2
    sy = 50

    cards = []
    for i, (title, line1, line2, tags, color, emoji) in enumerate(projects):
        col = i % 2
        row = i // 2
        x = sx + col * (cw + gx)
        y = sy + row * (ch + gy)

        pills = []
        px = 18
        for t in tags:
            tw = len(t) * 6.8 + 18
            pills.append(
                f'<rect x="{px}" y="76" width="{tw:.0f}" height="20" rx="10" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-width="0.9" stroke-opacity="0.5"/>'
                f'<text x="{px + tw / 2:.1f}" y="89.5" fill="{color}" font-family="{FONT}" font-size="9.5" font-weight="600" text-anchor="middle">{t}</text>'
            )
            px += tw + 8

        cards.append(f"""
  <g class="proj" style="animation-delay:{i * 0.1:.2f}s" transform="translate({x:.1f}, {y:.1f})">
    <rect width="{cw}" height="{ch}" rx="12" fill="#0f172a" stroke="{color}" stroke-width="1" stroke-opacity="0.4"/>
    <rect x="0" y="0" width="4" height="{ch}" rx="2" fill="{color}"/>
    <text x="18" y="30" fill="#f8fafc" font-family="{SANS}" font-size="15" font-weight="700">{title}</text>
    <text x="{cw - 18}" y="29" fill="#64748b" font-family="{FONT}" font-size="10" text-anchor="end">↗ 2026</text>
    <text x="18" y="50" fill="#94a3b8" font-family="{SANS}" font-size="12">{line1}</text>
    <text x="18" y="65" fill="#94a3b8" font-family="{SANS}" font-size="12">{line2}</text>
    {"".join(pills)}
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d1420"/>
      <stop offset="100%" stop-color="#080c12"/>
    </linearGradient>
    <linearGradient id="borderShimmer" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#fbbf24" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#14b8a6" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .border-trace {{ animation: trace 10s linear infinite; }}
    @keyframes trace {{
      from {{ stroke-dashoffset: 0; }}
      to {{ stroke-dashoffset: -{2 * (w + h)}; }}
    }}
    .proj {{ opacity: 0; animation: show 0.65s cubic-bezier(0.16, 1, 0.3, 1) forwards; }}
    @keyframes show {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
  </style>
  {window_chrome(w, h, "basitali08@github: ~/featured-builds --2026")}
  {"".join(cards)}
</svg>
"""


def build_divider() -> str:
    w, h = 860, 18
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="divLine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0d1117" stop-opacity="0"/>
      <stop offset="25%" stop-color="#1f6feb" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#a855f7" stop-opacity="0.9"/>
      <stop offset="75%" stop-color="#14b8a6" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#0d1117" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#f0abfc" stop-opacity="1"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect x="0" y="8" width="{w}" height="2" rx="1" fill="url(#divLine)"/>
  <rect x="-180" y="7" width="180" height="4" rx="2" fill="url(#sweep)">
    <animate attributeName="x" from="-180" to="{w + 180}" dur="4.2s" repeatCount="indefinite"/>
  </rect>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    outputs = {
        "hero-banner.svg": build_hero_banner(),
        "skills-matrix.svg": build_skills_matrix(),
        "agent-pipeline.svg": build_agent_pipeline(),
        "projects-showcase.svg": build_projects_showcase(),
        "divider.svg": build_divider(),
    }
    for name, content in outputs.items():
        path = ASSETS / name
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
