#!/usr/bin/env python3
from pathlib import Path

FONT = "'JetBrains Mono', 'Fira Code', ui-monospace, SFMono-Regular, monospace"
SANS = "'Space Grotesk', 'Arial Black', system-ui, sans-serif"


def section_header(tag: str, title: str, bg: str, accent: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 54" width="100%">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      .s {{ font-family: {SANS}; font-weight: 900; }}
      @keyframes zap {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(4px); }} }}
      .z {{ animation: zap 1.2s ease-in-out infinite; }}
    </style>
    <pattern id="hstripe" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="6" height="12" fill="#000" opacity="0.16" />
    </pattern>
  </defs>
  <rect x="10" y="10" width="824" height="38" fill="#000" />
  <rect x="4" y="4" width="824" height="38" fill="{bg}" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="824" height="38" fill="url(#hstripe)" />
  <rect x="4" y="4" width="92" height="38" fill="#000" />
  <text x="50" y="29" text-anchor="middle" class="m" font-size="16" fill="{accent}">{tag}</text>
  <text x="114" y="30" class="s" font-size="20" fill="#000" letter-spacing="1.2">{title}</text>
  <text x="808" y="30" text-anchor="end" class="m z" font-size="18" fill="#000">/// ✦</text>
</svg>
"""


def tile_wrap(bg: str, header_bg: str, label: str, extra_css: str, body: str, dark_canvas: bool = False) -> str:
    canvas = "#121214" if dark_canvas else "#FFFFFF"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 132" width="180" height="132">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      {extra_css}
    </style>
    <pattern id="d" width="12" height="12" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1.1" fill="{'#FFF' if dark_canvas else '#000'}" opacity="0.14" />
    </pattern>
  </defs>
  <rect x="10" y="10" width="164" height="116" fill="#000" />
  <rect x="4" y="4" width="164" height="116" fill="{canvas}" stroke="#000" stroke-width="3.5" />
  <rect x="6" y="6" width="160" height="82" fill="{bg}" />
  <rect x="6" y="6" width="160" height="82" fill="url(#d)" />
  <line x1="4" y1="88" x2="168" y2="88" stroke="#000" stroke-width="3.5" />
  <rect x="6" y="90" width="160" height="28" fill="{header_bg}" />
  <text x="86" y="109" text-anchor="middle" class="m" font-size="14" fill="#000" letter-spacing="0.8">{label}</text>
  {body}
</svg>
"""


FILES: dict[str, str] = {}

# ==============================================================================
# 0. HERO BANNER
# ==============================================================================
FILES["assets/hero.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 245" width="100%">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      .s {{ font-family: {SANS}; font-weight: 900; }}
      @keyframes bobA {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-7px); }} }}
      @keyframes bobB {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(7px); }} }}
      @keyframes spin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
      @keyframes ticker {{ 0% {{ transform: translateX(0); }} 100% {{ transform: translateX(-820px); }} }}
      .ba {{ animation: bobA 2.4s ease-in-out infinite; }}
      .bb {{ animation: bobB 2.8s ease-in-out infinite; }}
      .sp {{ animation: spin 10s linear infinite; }}
      .cur {{ animation: blink 0.9s step-end infinite; }}
      .tk {{ animation: ticker 13s linear infinite; }}
    </style>
    <pattern id="popDots" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="3" cy="3" r="1.6" fill="#000" opacity="0.16" />
    </pattern>
    <pattern id="hazard" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="9" height="18" fill="#000" />
      <rect x="9" width="9" height="18" fill="#FFDE00" />
    </pattern>
    <clipPath id="tkClip"><rect x="10" y="198" width="812" height="32" /></clipPath>
  </defs>

  <!-- Hard Shadow -->
  <rect x="14" y="14" width="820" height="224" fill="#000" />
  <!-- Main Pop Canvas -->
  <rect x="6" y="6" width="820" height="224" fill="#00E5FF" stroke="#000" stroke-width="4" />
  <rect x="8" y="46" width="816" height="150" fill="url(#popDots)" />

  <!-- Top Bar -->
  <rect x="6" y="6" width="820" height="40" fill="#FF2E93" stroke="#000" stroke-width="4" />
  <rect x="22" y="18" width="16" height="16" fill="#FFDE00" stroke="#000" stroke-width="2.5" />
  <rect x="46" y="18" width="16" height="16" fill="#A3FF12" stroke="#000" stroke-width="2.5" />
  <rect x="70" y="18" width="16" height="16" fill="#FFFFFF" stroke="#000" stroke-width="2.5" />
  <text x="102" y="31" class="m" font-size="14" fill="#FFFFFF" letter-spacing="1.2">PRANAM! // apathete-str@kolkata</text>

  <!-- Hazard Strip on Top Right -->
  <rect x="650" y="14" width="162" height="24" fill="url(#hazard)" stroke="#000" stroke-width="2.5" />
  <rect x="668" y="17" width="126" height="18" fill="#000" />
  <text x="731" y="30" text-anchor="middle" class="m" font-size="11.5" fill="#A3FF12">● ONLINE &amp; HACKING</text>

  <!-- Tilted Intro Sticker -->
  <g transform="translate(34, 60) rotate(-3)">
    <rect x="4" y="4" width="126" height="26" fill="#000" />
    <rect x="0" y="0" width="126" height="26" fill="#FFDE00" stroke="#000" stroke-width="3" />
    <text x="63" y="18" text-anchor="middle" class="m" font-size="13" fill="#000">PRANAM! ⚡</text>
  </g>

  <!-- Chunky 3D Pop Wordmark -->
  <text x="41" y="142" class="s" font-size="58" fill="#000" letter-spacing="-1.5">ANSHUMAN RAY</text>
  <text x="35" y="136" class="s" font-size="58" fill="#FFDE00" stroke="#000" stroke-width="3.5" letter-spacing="-1.5">ANSHUMAN RAY</text>

  <!-- Terminal Subtitle Box -->
  <rect x="38" y="154" width="496" height="32" fill="#000" />
  <rect x="34" y="150" width="496" height="32" fill="#FFFFFF" stroke="#000" stroke-width="3" />
  <text x="48" y="171" class="m" font-size="13" fill="#000">&gt; CS MAJOR • LINUX HOPPER • RUST + OPEN SOURCE</text>
  <rect x="498" y="158" width="11" height="16" fill="#FF2E93" class="cur" />

  <!-- Floating Funky Stickers -->
  <g transform="translate(566, 68)">
    <g class="ba">
      <g transform="rotate(-4)">
        <rect x="5" y="5" width="142" height="38" fill="#000" />
        <rect x="0" y="0" width="142" height="38" fill="#A3FF12" stroke="#000" stroke-width="3" />
        <text x="71" y="24" text-anchor="middle" class="m" font-size="14" fill="#000">ZERO BLOAT ⚡</text>
      </g>
    </g>
  </g>

  <g transform="translate(578, 128)">
    <g class="bb">
      <g transform="rotate(3)">
        <rect x="5" y="5" width="146" height="38" fill="#000" />
        <rect x="0" y="0" width="146" height="38" fill="#A855F7" stroke="#000" stroke-width="3" />
        <text x="73" y="24" text-anchor="middle" class="m" font-size="14" fill="#FFF">FOSS &amp; ROMS</text>
      </g>
    </g>
  </g>

  <!-- Spinning Pop Starburst -->
  <g transform="translate(768, 122)">
    <g class="sp">
      <polygon points="0,-42 10,-25 30,-30 25,-10 42,0 25,10 30,30 10,25 0,42 -10,25 -30,30 -25,10 -42,0 -25,-10 -30,-30 -10,-25"
        fill="#FF6B00" stroke="#000" stroke-width="3.5" />
    </g>
    <text x="0" y="5" text-anchor="middle" class="m" font-size="13" fill="#FFF">DEV</text>
  </g>

  <!-- Bottom Scrolling Ticker Strip -->
  <rect x="6" y="196" width="820" height="34" fill="#000" />
  <g clip-path="url(#tkClip)">
    <g class="tk">
      <text x="0" y="218" class="m" font-size="13.5" fill="#FFDE00" textLength="800" lengthAdjust="spacing">
        ★ RUST ★ C++ ★ PYTHON ★ JAVA ★ LINUX ★ CUSTOM ROMS ★ DUNE ★ STAR WARS ★ ASTRONOMY ★ KOLKATA
      </text>
      <text x="820" y="218" class="m" font-size="13.5" fill="#FFDE00" textLength="800" lengthAdjust="spacing">
        ★ RUST ★ C++ ★ PYTHON ★ JAVA ★ LINUX ★ CUSTOM ROMS ★ DUNE ★ STAR WARS ★ ASTRONOMY ★ KOLKATA
      </text>
    </g>
  </g>
</svg>
"""

# ==============================================================================
# SECTION HEADERS
# ==============================================================================
FILES["assets/headers/languages.svg"]  = section_header("01", "LANGUAGES",              "#FFDE00", "#A3FF12")
FILES["assets/headers/frameworks.svg"] = section_header("02", "FRAMEWORKS & PLATFORMS", "#00E5FF", "#FFDE00")
FILES["assets/headers/interests.svg"]  = section_header("03", "TECH INTERESTS",         "#A3FF12", "#FF2E93")
FILES["assets/headers/lore.svg"]       = section_header("04", "LORE & COSMOS",          "#FF2E93", "#FFDE00")
FILES["assets/headers/roots.svg"]      = section_header("05", "ROOTS & CAMPUS",         "#FF6B00", "#00E5FF")
FILES["assets/headers/connect.svg"]    = section_header("06", "FIND ME HERE",           "#A855F7", "#A3FF12")

# ==============================================================================
# 1. LANGUAGES (ALL VISIBLE, EACH WITH ITS OWN ANIMATION)
# ==============================================================================

# Rust — Scuttling Ferris Crab with pinching claws!
FILES["assets/lang/rust.svg"] = tile_wrap(
    bg="#FF6B00", header_bg="#FFDE00", label="RUST",
    extra_css="""
      @keyframes scuttle { 0%, 100% { transform: translateX(-14px) rotate(-3deg); } 50% { transform: translateX(14px) rotate(3deg); } }
      @keyframes pinchL { 0%, 100% { transform: rotate(0deg); } 50% { transform: rotate(-22deg); } }
      @keyframes pinchR { 0%, 100% { transform: rotate(0deg); } 50% { transform: rotate(22deg); } }
      .crab { animation: scuttle 1.4s ease-in-out infinite; }
      .cl { animation: pinchL 0.45s ease-in-out infinite; }
      .cr { animation: pinchR 0.45s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 52)">
      <g class="crab">
        <!-- Legs -->
        <path d="M-24,10 L-36,20 M-18,14 L-26,24 M24,10 L36,20 M18,14 L26,24" stroke="#000" stroke-width="4" stroke-linecap="round" />
        <!-- Left Claw -->
        <g transform="translate(-26, -6)"><g class="cl">
          <path d="M0,0 C-14,-16 -22,-6 -12,4 C-18,6 -12,14 -2,6 Z" fill="#FF2E93" stroke="#000" stroke-width="3" />
        </g></g>
        <!-- Right Claw -->
        <g transform="translate(26, -6)"><g class="cr">
          <path d="M0,0 C14,-16 22,-6 12,4 C18,6 12,14 2,6 Z" fill="#FF2E93" stroke="#000" stroke-width="3" />
        </g></g>
        <!-- Spiky Ferris Shell -->
        <ellipse cx="0" cy="4" rx="28" ry="18" fill="#FF3B00" stroke="#000" stroke-width="3.5" />
        <polygon points="-16,-12 -10,-22 -4,-13 2,-23 8,-13 15,-21 18,-11" fill="#FF3B00" stroke="#000" stroke-width="3" stroke-linejoin="round" />
        <!-- Googly Eyes -->
        <circle cx="-10" cy="0" r="6" fill="#FFF" stroke="#000" stroke-width="2.5" />
        <circle cx="10" cy="0" r="6" fill="#FFF" stroke="#000" stroke-width="2.5" />
        <circle cx="-9" cy="0" r="2.6" fill="#000" />
        <circle cx="11" cy="0" r="2.6" fill="#000" />
        <path d="M-7,10 Q0,15 7,10" fill="none" stroke="#000" stroke-width="2.5" stroke-linecap="round" />
      </g>
    </g>"""
)

# C++ — Bouncing ++ sparks
FILES["assets/lang/cpp.svg"] = tile_wrap(
    bg="#00E5FF", header_bg="#FFDE00", label="C++",
    extra_css="""
      @keyframes pop1 { 0%, 100% { transform: translateY(0) scale(1); } 50% { transform: translateY(-7px) scale(1.15); } }
      @keyframes pop2 { 0%, 100% { transform: translateY(0) scale(1); } 50% { transform: translateY(-7px) scale(1.15); } }
      .p1 { animation: pop1 1.1s ease-in-out infinite; }
      .p2 { animation: pop2 1.1s ease-in-out infinite 0.25s; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <polygon points="-24,-28 24,-28 42,0 24,28 -24,28 -42,0" fill="#1D4ED8" stroke="#000" stroke-width="3.5" />
      <text x="-18" y="13" class="m" font-size="38" fill="#FFF" stroke="#000" stroke-width="1.5">C</text>
      <g transform="translate(12, 2)"><g class="p1"><text x="0" y="8" text-anchor="middle" class="m" font-size="24" fill="#FFDE00" stroke="#000" stroke-width="1.2">+</text></g></g>
      <g transform="translate(27, 2)"><g class="p2"><text x="0" y="8" text-anchor="middle" class="m" font-size="24" fill="#A3FF12" stroke="#000" stroke-width="1.2">+</text></g></g>
    </g>"""
)

# C — Pointer arrow pulsing to memory block
FILES["assets/lang/c.svg"] = tile_wrap(
    bg="#A855F7", header_bg="#A3FF12", label="C LANG",
    extra_css="""
      @keyframes ptr { 0%, 100% { transform: translateX(-6px); } 50% { transform: translateX(6px); } }
      .pt { animation: ptr 1.1s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <rect x="-56" y="-20" width="44" height="40" fill="#FFDE00" stroke="#000" stroke-width="3.5" />
      <text x="-34" y="8" text-anchor="middle" class="m" font-size="24" fill="#000">*C</text>
      <g class="pt">
        <line x1="-8" y1="0" x2="14" y2="0" stroke="#FFF" stroke-width="4" />
        <polygon points="10,-8 22,0 10,8" fill="#A3FF12" stroke="#000" stroke-width="2" />
      </g>
      <rect x="24" y="-20" width="38" height="40" fill="#00E5FF" stroke="#000" stroke-width="3.5" />
      <text x="43" y="-3" text-anchor="middle" class="m" font-size="10" fill="#000">0xFF</text>
      <text x="43" y="13" text-anchor="middle" class="m" font-size="11" fill="#000">MEM</text>
    </g>"""
)

# Python — Slithering dual-color snakes
FILES["assets/lang/python.svg"] = tile_wrap(
    bg="#A3FF12", header_bg="#00E5FF", label="PYTHON",
    extra_css="""
      @keyframes slitherA { 0%, 100% { transform: translate(0, 0); } 50% { transform: translate(-5px, -4px); } }
      @keyframes slitherB { 0%, 100% { transform: translate(0, 0); } 50% { transform: translate(5px, 4px); } }
      .sa { animation: slitherA 1.5s ease-in-out infinite; }
      .sb { animation: slitherB 1.5s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 47)">
      <!-- Blue Top Snake -->
      <g class="sa">
        <path d="M-28,4 L-28,-14 Q-28,-28 -10,-28 L12,-28 Q26,-28 26,-14 L26,-2 L-6,-2 Q-14,-2 -14,4 Z" fill="#2563EB" stroke="#000" stroke-width="3.2" />
        <circle cx="-12" cy="-18" r="3.2" fill="#FFF" stroke="#000" stroke-width="1.5" />
      </g>
      <!-- Yellow Bottom Snake -->
      <g class="sb">
        <path d="M28,-4 L28,14 Q28,28 10,28 L-12,28 Q-26,28 -26,14 L-26,2 L6,2 Q14,2 14,-4 Z" fill="#FFDE00" stroke="#000" stroke-width="3.2" />
        <circle cx="12" cy="18" r="3.2" fill="#000" />
      </g>
    </g>"""
)

# Java — Hot steaming cup with animated rising steam!
FILES["assets/lang/java.svg"] = tile_wrap(
    bg="#FF2E93", header_bg="#FFDE00", label="JAVA",
    extra_css="""
      @keyframes steam { 0% { transform: translateY(6px); opacity: 0; } 40% { opacity: 1; } 100% { transform: translateY(-12px); opacity: 0; } }
      .st1 { animation: steam 1.6s ease-out infinite; }
      .st2 { animation: steam 1.6s ease-out infinite 0.5s; }
      .st3 { animation: steam 1.6s ease-out infinite 1.0s; }
    """,
    body="""
    <g transform="translate(86, 56)">
      <!-- Hot Steam Waves -->
      <path d="M-12,-22 Q-18,-30 -10,-38" fill="none" stroke="#FFDE00" stroke-width="3.5" stroke-linecap="round" class="st1" />
      <path d="M0,-24 Q6,-32 -2,-40" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-linecap="round" class="st2" />
      <path d="M12,-22 Q18,-30 10,-38" fill="none" stroke="#FFDE00" stroke-width="3.5" stroke-linecap="round" class="st3" />
      <!-- Cup Handle -->
      <path d="M22,-12 C38,-12 38,8 20,8" fill="none" stroke="#000" stroke-width="7" />
      <path d="M22,-12 C36,-12 36,8 20,8" fill="none" stroke="#FFF" stroke-width="3" />
      <!-- Cup Body -->
      <path d="M-24,-16 L24,-16 L18,16 L-18,16 Z" fill="#FFF" stroke="#000" stroke-width="3.5" stroke-linejoin="round" />
      <rect x="-18" y="-12" width="36" height="7" fill="#78350F" />
      <!-- Saucer -->
      <rect x="-32" y="16" width="64" height="8" rx="3" fill="#FFDE00" stroke="#000" stroke-width="3" />
    </g>"""
)

# JavaScript — Zapping electric lightning
FILES["assets/lang/js.svg"] = tile_wrap(
    bg="#FFDE00", header_bg="#FF2E93", label="JAVASCRIPT",
    extra_css="""
      @keyframes zap { 0%, 80%, 100% { transform: scale(1) rotate(0deg); } 86% { transform: scale(1.2) rotate(-6deg); } 93% { transform: scale(1.1) rotate(5deg); } }
      .zp { animation: zap 1.6s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <rect x="-46" y="-24" width="52" height="48" fill="#000" />
      <text x="-20" y="12" text-anchor="middle" class="m" font-size="28" fill="#FFDE00">JS</text>
      <g transform="translate(26, 0)"><g class="zp">
        <polygon points="4,-28 -14,2 0,2 -8,28 18,-4 4,-4" fill="#FF2E93" stroke="#000" stroke-width="3" stroke-linejoin="miter" />
      </g></g>
    </g>"""
)

# Bash / Shell — Blinking terminal prompt
FILES["assets/lang/bash.svg"] = tile_wrap(
    bg="#18181B", header_bg="#A3FF12", label="BASH / FISH", dark_canvas=True,
    extra_css="""
      @keyframes cur { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
      .c { animation: cur 0.85s step-end infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <rect x="-56" y="-26" width="112" height="52" fill="#000" stroke="#A3FF12" stroke-width="3" />
      <text x="-44" y="10" class="m" font-size="26" fill="#A3FF12">&gt;_</text>
      <rect x="0" y="-12" width="16" height="24" fill="#FFDE00" class="c" />
      <text x="24" y="8" class="m" font-size="14" fill="#00E5FF">sh</text>
    </g>"""
)

# SQL — Pulsing stacked database cylinders
FILES["assets/lang/sql.svg"] = tile_wrap(
    bg="#00E5FF", header_bg="#A855F7", label="SQL",
    extra_css="""
      @keyframes pulseDisk { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
      .d1 { animation: pulseDisk 1.4s ease-in-out infinite; }
      .d2 { animation: pulseDisk 1.4s ease-in-out infinite 0.3s; }
    """,
    body="""
    <g transform="translate(86, 52)">
      <path d="M-32,2 L-32,18 A32,10 0 0,0 32,18 L32,2 Z" fill="#FF6B00" stroke="#000" stroke-width="3" />
      <ellipse cx="0" cy="2" rx="32" ry="10" fill="#FFDE00" stroke="#000" stroke-width="3" />
      <g class="d2">
        <path d="M-32,-12 L-32,2 A32,10 0 0,0 32,2 L32,-12 Z" fill="#A3FF12" stroke="#000" stroke-width="3" />
        <ellipse cx="0" cy="-12" rx="32" ry="10" fill="#FF2E93" stroke="#000" stroke-width="3" />
      </g>
      <g class="d1">
        <ellipse cx="0" cy="-22" rx="32" ry="10" fill="#FFDE00" stroke="#000" stroke-width="3" />
      </g>
    </g>"""
)

# ==============================================================================
# 2. FRAMEWORKS & PLATFORMS (INCLUDING FLAPPING LINUX TUX!)
# ==============================================================================

# Linux — Tux Penguin Flapping Its Wings!
FILES["assets/fw/linux.svg"] = tile_wrap(
    bg="#FFDE00", header_bg="#A3FF12", label="LINUX",
    extra_css="""
      @keyframes flapL { 0%, 100% { transform: rotate(10deg); } 50% { transform: rotate(-42deg); } }
      @keyframes flapR { 0%, 100% { transform: rotate(-10deg); } 50% { transform: rotate(42deg); } }
      @keyframes hop { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
      .fl { animation: flapL 0.65s ease-in-out infinite; }
      .fr { animation: flapR 0.65s ease-in-out infinite; }
      .hp { animation: hop 0.65s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 50)">
      <g class="hp">
        <!-- Left Flapping Wing -->
        <g transform="translate(-20, 0)"><g class="fl">
          <ellipse cx="-12" cy="4" rx="14" ry="7" fill="#111" stroke="#000" stroke-width="3" />
        </g></g>
        <!-- Right Flapping Wing -->
        <g transform="translate(20, 0)"><g class="fr">
          <ellipse cx="12" cy="4" rx="14" ry="7" fill="#111" stroke="#000" stroke-width="3" />
        </g></g>
        <!-- Feet -->
        <ellipse cx="-10" cy="28" rx="10" ry="5" fill="#FF6B00" stroke="#000" stroke-width="2.5" />
        <ellipse cx="10" cy="28" rx="10" ry="5" fill="#FF6B00" stroke="#000" stroke-width="2.5" />
        <!-- Tux Body & Belly -->
        <ellipse cx="0" cy="6" rx="22" ry="24" fill="#111" stroke="#000" stroke-width="3" />
        <ellipse cx="0" cy="10" rx="14" ry="17" fill="#FFF" />
        <!-- Head -->
        <circle cx="0" cy="-16" r="15" fill="#111" stroke="#000" stroke-width="3" />
        <circle cx="-5" cy="-18" r="4" fill="#FFF" /><circle cx="-4" cy="-18" r="2" fill="#000" />
        <circle cx="5" cy="-18" r="4" fill="#FFF" /><circle cx="6" cy="-18" r="2" fill="#000" />
        <!-- Beak -->
        <polygon points="-6,-11 6,-11 0,-4" fill="#FF6B00" stroke="#000" stroke-width="2" />
      </g>
    </g>"""
)

# React — Spinning Atomic Rings
FILES["assets/fw/react.svg"] = tile_wrap(
    bg="#111113", header_bg="#00E5FF", label="REACT", dark_canvas=True,
    extra_css="""
      @keyframes spinAtom { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
      .at { animation: spinAtom 5.5s linear infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <g class="at">
        <ellipse cx="0" cy="0" rx="34" ry="13" fill="none" stroke="#00E5FF" stroke-width="3.5" />
        <ellipse cx="0" cy="0" rx="34" ry="13" fill="none" stroke="#FF2E93" stroke-width="3.5" transform="rotate(60)" />
        <ellipse cx="0" cy="0" rx="34" ry="13" fill="none" stroke="#FFDE00" stroke-width="3.5" transform="rotate(120)" />
      </g>
      <circle cx="0" cy="0" r="7" fill="#A3FF12" stroke="#000" stroke-width="2.5" />
    </g>"""
)

# Tauri — Counter-Rotating Orbiting Halves
FILES["assets/fw/tauri.svg"] = tile_wrap(
    bg="#00E5FF", header_bg="#FFDE00", label="TAURI v2",
    extra_css="""
      @keyframes rot { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
      .rt { animation: rot 4.2s linear infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <g class="rt">
        <path d="M-26,-6 A26,26 0 0,1 22,-16" fill="none" stroke="#FFDE00" stroke-width="9" stroke-linecap="round" />
        <path d="M-26,-6 A26,26 0 0,1 22,-16" fill="none" stroke="#000" stroke-width="3" stroke-linecap="round" />
        <path d="M26,6 A26,26 0 0,1 -22,16" fill="none" stroke="#FF2E93" stroke-width="9" stroke-linecap="round" />
        <path d="M26,6 A26,26 0 0,1 -22,16" fill="none" stroke="#000" stroke-width="3" stroke-linecap="round" />
        <circle cx="-12" cy="-6" r="8" fill="#FFDE00" stroke="#000" stroke-width="3" />
        <circle cx="12" cy="6" r="8" fill="#FF2E93" stroke="#000" stroke-width="3" />
      </g>
    </g>"""
)

# Flutter — Darting Winged Chevron
FILES["assets/fw/flutter.svg"] = tile_wrap(
    bg="#A855F7", header_bg="#00E5FF", label="FLUTTER",
    extra_css="""
      @keyframes flutterWing { 0%, 100% { transform: translate(0, 0) rotate(0deg); } 50% { transform: translate(5px, -5px) rotate(-6deg); } }
      .fw { animation: flutterWing 1.2s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <g class="fw">
        <polygon points="-24,0 6,-28 24,-28 -6,0" fill="#00E5FF" stroke="#000" stroke-width="3" />
        <polygon points="-6,0 16,-14 28,-2 6,14" fill="#FFDE00" stroke="#000" stroke-width="3" />
        <polygon points="-6,0 6,14 24,28 6,28 -14,8" fill="#FFFFFF" stroke="#000" stroke-width="3" />
      </g>
    </g>"""
)

# Node.js — Pulsing Neon Hexagon
FILES["assets/fw/node.svg"] = tile_wrap(
    bg="#A3FF12", header_bg="#FFDE00", label="NODE.JS",
    extra_css="""
      @keyframes pulseHex { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.12); } }
      .hx { animation: pulseHex 1.3s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <g class="hx">
        <polygon points="0,-30 27,-15 27,15 0,30 -27,15 -27,-15" fill="#16A34A" stroke="#000" stroke-width="3.5" />
        <text x="0" y="7" text-anchor="middle" class="m" font-size="16" fill="#FFF">JS</text>
      </g>
    </g>"""
)

# Svelte 5 — Bouncing Flame
FILES["assets/fw/svelte.svg"] = tile_wrap(
    bg="#FF6B00", header_bg="#FFDE00", label="SVELTE 5",
    extra_css="""
      @keyframes flame { 0%, 100% { transform: translateY(0) scale(1); } 50% { transform: translateY(-6px) scale(1.08); } }
      .flm { animation: flame 1.2s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <g class="flm">
        <path d="M12,-28 C26,-18 24,-2 8,6 L16,14 C26,24 6,34 -12,24 C-26,14 -24,-2 -8,-10 L-16,-18 C-22,-28 0,-34 12,-28 Z"
          fill="#FF2E93" stroke="#000" stroke-width="3.5" />
        <text x="0" y="7" text-anchor="middle" class="m" font-size="22" fill="#FFDE00">S5</text>
      </g>
    </g>"""
)

# FastAPI — High-Speed Bolt
FILES["assets/fw/fastapi.svg"] = tile_wrap(
    bg="#FF2E93", header_bg="#A3FF12", label="FASTAPI",
    extra_css="""
      @keyframes zoom { 0%, 100% { transform: translateX(-6px); } 50% { transform: translateX(8px); } }
      .zm { animation: zoom 0.9s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <circle cx="0" cy="0" r="28" fill="#00E5FF" stroke="#000" stroke-width="3.5" />
      <g class="zm">
        <polygon points="4,-18 -12,2 0,2 -6,18 14,-2 2,-2" fill="#FFDE00" stroke="#000" stroke-width="2.5" />
      </g>
    </g>"""
)

# Tailwind CSS — Rippling Wind Waves
FILES["assets/fw/tailwind.svg"] = tile_wrap(
    bg="#00E5FF", header_bg="#FF2E93", label="TAILWIND",
    extra_css="""
      @keyframes waveA { 0%, 100% { transform: translateX(-5px); } 50% { transform: translateX(6px); } }
      @keyframes waveB { 0%, 100% { transform: translateX(5px); } 50% { transform: translateX(-6px); } }
      .wa { animation: waveA 1.6s ease-in-out infinite; }
      .wb { animation: waveB 1.6s ease-in-out infinite; }
    """,
    body="""
    <g transform="translate(86, 48)">
      <g class="wa">
        <path d="M-32,-4 Q-16,-24 0,-8 T32,-12 Q16,8 0,-2 T-32,-4 Z" fill="#FFDE00" stroke="#000" stroke-width="3" />
      </g>
      <g class="wb">
        <path d="M-32,14 Q-16,-6 0,10 T32,6 Q16,26 0,16 T-32,14 Z" fill="#FFFFFF" stroke="#000" stroke-width="3" />
      </g>
    </g>"""
)

# ==============================================================================
# 3. TECH INTERESTS (4 SEPARATE ANIMATED CARDS)
# ==============================================================================

# Distro Hopping — Tux hopping across colorful distro pads!
FILES["assets/interests/distro-hopping.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 144" width="210" height="144">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes hopPath {{
        0%   {{ transform: translate(-54px, 0px); }}
        16%  {{ transform: translate(-27px, -22px); }}
        33%  {{ transform: translate(0px, 0px); }}
        50%  {{ transform: translate(27px, -22px); }}
        66%  {{ transform: translate(54px, 0px); }}
        83%  {{ transform: translate(0px, -26px); }}
        100% {{ transform: translate(-54px, 0px); }}
      }}
      .tux {{ animation: hopPath 3.2s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="10" y="10" width="194" height="128" fill="#000" />
  <rect x="4" y="4" width="194" height="128" fill="#FFDE00" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="194" height="30" fill="#00E5FF" stroke="#000" stroke-width="3.5" />
  <text x="101" y="24" text-anchor="middle" class="m" font-size="12" fill="#000">LINUX DISTRO HOPPING</text>

  <!-- Distro Stepping Pads -->
  <rect x="18" y="96" width="50" height="24" fill="#00E5FF" stroke="#000" stroke-width="2.5" />
  <text x="43" y="112" text-anchor="middle" class="m" font-size="10" fill="#000">ARCH</text>
  <rect x="76" y="96" width="52" height="24" fill="#A3FF12" stroke="#000" stroke-width="2.5" />
  <text x="102" y="112" text-anchor="middle" class="m" font-size="10" fill="#000">CACHY</text>
  <rect x="136" y="96" width="52" height="24" fill="#FF6B00" stroke="#000" stroke-width="2.5" />
  <text x="162" y="112" text-anchor="middle" class="m" font-size="10" fill="#FFF">UBUNTU</text>

  <!-- Hopping Mini Tux -->
  <g transform="translate(102, 82)">
    <g class="tux">
      <ellipse cx="0" cy="0" rx="13" ry="15" fill="#111" stroke="#000" stroke-width="2.5" />
      <ellipse cx="0" cy="3" rx="8" ry="10" fill="#FFF" />
      <circle cx="-4" cy="-6" r="2.5" fill="#FFF" /><circle cx="-3.5" cy="-6" r="1.2" fill="#000" />
      <circle cx="4" cy="-6" r="2.5" fill="#FFF" /><circle cx="4.5" cy="-6" r="1.2" fill="#000" />
      <polygon points="-4,-2 4,-2 0,3" fill="#FF6B00" stroke="#000" stroke-width="1.5" />
    </g>
  </g>
</svg>
"""

# Custom ROM / LineageOS / GSI — Phone flashing + LineageOS 3-node wave!
FILES["assets/interests/custom-rom.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 144" width="210" height="144">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes flashBar {{ 0% {{ width: 6px; }} 80% {{ width: 44px; }} 100% {{ width: 44px; }} }}
      @keyframes nodePop {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(1.25); }} }}
      .fb {{ animation: flashBar 2.2s ease-in-out infinite; }}
      .n1 {{ animation: nodePop 1.5s ease-in-out infinite; }}
      .n2 {{ animation: nodePop 1.5s ease-in-out infinite 0.4s; }}
    </style>
  </defs>
  <rect x="10" y="10" width="194" height="128" fill="#000" />
  <rect x="4" y="4" width="194" height="128" fill="#121214" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="194" height="30" fill="#A3FF12" stroke="#000" stroke-width="3.5" />
  <text x="101" y="24" text-anchor="middle" class="m" font-size="11.5" fill="#000">CUSTOM ROM • LINEAGE • GSI</text>

  <!-- Phone Flashing Bootloader -->
  <rect x="20" y="44" width="60" height="78" rx="6" fill="#27272A" stroke="#FFF" stroke-width="3" />
  <rect x="25" y="52" width="50" height="58" fill="#000" />
  <text x="50" y="68" text-anchor="middle" class="m" font-size="9" fill="#00E5FF">FLASHING</text>
  <text x="50" y="80" text-anchor="middle" class="m" font-size="8.5" fill="#A3FF12">GSI.IMG</text>
  <rect x="28" y="90" width="44" height="10" fill="#27272A" stroke="#FFF" stroke-width="1.5" />
  <rect x="28" y="90" width="20" height="10" fill="#A3FF12" class="fb" />

  <!-- LineageOS Iconic 3-Node Arc -->
  <g transform="translate(140, 74)">
    <path d="M-32,12 Q0,-18 32,12" fill="none" stroke="#00E5FF" stroke-width="4" />
    <g transform="translate(-32, 12)"><g class="n1"><circle cx="0" cy="0" r="8" fill="#00E5FF" stroke="#000" stroke-width="2.5" /></g></g>
    <g transform="translate(0, -4)"><g class="n2"><circle cx="0" cy="0" r="11" fill="#A3FF12" stroke="#000" stroke-width="2.5" /></g></g>
    <g transform="translate(32, 12)"><g class="n1"><circle cx="0" cy="0" r="8" fill="#00E5FF" stroke="#000" stroke-width="2.5" /></g></g>
  </g>
  <rect x="94" y="102" width="94" height="20" fill="#FF2E93" stroke="#000" stroke-width="2" />
  <text x="141" y="116" text-anchor="middle" class="m" font-size="10" fill="#FFF">UNLOCKED 🔓</text>
</svg>
"""

# Exploring Rust — Spinning Cargo Gear + Ferris Explorer
FILES["assets/interests/exploring-rust.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 144" width="210" height="144">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes gearSpin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
      @keyframes scan {{ 0%, 100% {{ transform: translate(-8px, -4px); }} 50% {{ transform: translate(8px, 4px); }} }}
      .gr {{ animation: gearSpin 6s linear infinite; }}
      .sc {{ animation: scan 2.2s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="10" y="10" width="194" height="128" fill="#000" />
  <rect x="4" y="4" width="194" height="128" fill="#FF6B00" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="194" height="30" fill="#FFDE00" stroke="#000" stroke-width="3.5" />
  <text x="101" y="24" text-anchor="middle" class="m" font-size="12" fill="#000">EXPLORING RUST</text>

  <!-- Spinning Gear -->
  <g transform="translate(64, 84)">
    <g class="gr">
      <polygon points="0,-32 7,-24 18,-27 19,-16 30,-12 24,-2 30,10 19,14 18,26 7,22 0,32 -7,22 -18,26 -19,14 -30,10 -24,-2 -30,-12 -19,-16 -18,-27 -7,-24"
        fill="#111" stroke="#FFDE00" stroke-width="2.5" />
      <circle cx="0" cy="0" r="14" fill="#FFDE00" stroke="#000" stroke-width="3" />
    </g>
    <text x="0" y="5" text-anchor="middle" class="m" font-size="13" fill="#000">RS</text>
  </g>

  <!-- Scanning Magnifier + Badge -->
  <g transform="translate(142, 74)">
    <g class="sc">
      <line x1="12" y1="12" x2="26" y2="26" stroke="#000" stroke-width="7" stroke-linecap="round" />
      <circle cx="0" cy="0" r="18" fill="#00E5FF" stroke="#000" stroke-width="3.5" />
      <text x="0" y="5" text-anchor="middle" class="m" font-size="11" fill="#000">&amp;mut</text>
    </g>
  </g>
  <rect x="112" y="104" width="76" height="18" fill="#000" />
  <text x="150" y="117" text-anchor="middle" class="m" font-size="9.5" fill="#A3FF12">FEARLESS</text>
</svg>
"""

# Open Source Community — Animated Git Merge + Pulsing Community Heart
FILES["assets/interests/opensource.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 144" width="210" height="144">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes beat {{ 0%, 100% {{ transform: scale(1); }} 35% {{ transform: scale(1.22); }} 60% {{ transform: scale(0.95); }} }}
      @keyframes packet {{ 0% {{ transform: translateY(28px); opacity: 0; }} 50% {{ opacity: 1; }} 100% {{ transform: translateY(-28px); opacity: 0; }} }}
      .ht {{ animation: beat 1.3s ease-in-out infinite; }}
      .pk {{ animation: packet 1.8s linear infinite; }}
    </style>
  </defs>
  <rect x="10" y="10" width="194" height="128" fill="#000" />
  <rect x="4" y="4" width="194" height="128" fill="#A855F7" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="194" height="30" fill="#FF2E93" stroke="#000" stroke-width="3.5" />
  <text x="101" y="24" text-anchor="middle" class="m" font-size="11.5" fill="#FFF">OPEN SOURCE COMMUNITY</text>

  <!-- Git Branch Graph -->
  <line x1="42" y1="48" x2="42" y2="118" stroke="#000" stroke-width="5" />
  <path d="M42,102 C78,102 78,66 42,66" fill="none" stroke="#FFDE00" stroke-width="5" />
  <circle cx="42" cy="54" r="8" fill="#A3FF12" stroke="#000" stroke-width="3" />
  <circle cx="42" cy="112" r="8" fill="#00E5FF" stroke="#000" stroke-width="3" />
  <circle cx="69" cy="84" r="8" fill="#FFDE00" stroke="#000" stroke-width="3" />
  <circle cx="42" cy="84" r="4" fill="#FFF" class="pk" />

  <!-- Pulsing FOSS Heart -->
  <g transform="translate(142, 74)">
    <g class="ht">
      <path d="M0,20 C-28,4 -28,-18 -12,-18 C-4,-18 0,-10 0,-10 C0,-10 4,-18 12,-18 C28,-18 28,4 0,20 Z"
        fill="#FF2E93" stroke="#000" stroke-width="3.5" />
    </g>
  </g>
  <rect x="102" y="102" width="82" height="20" fill="#FFDE00" stroke="#000" stroke-width="2.5" />
  <text x="143" y="116" text-anchor="middle" class="m" font-size="10" fill="#000">PR MERGED</text>
</svg>
"""

# ==============================================================================
# 4. LORE & COSMOS (DUNE, HARRY POTTER, STAR WARS RED VS WHITE, LOTR, ASTRONOMY)
# ==============================================================================

# Dune — Dramatic Shai-Hulud Sandworm bursting from Arrakis dunes!
FILES["assets/lore/dune.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 165" width="270" height="165">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes rise {{ 0%, 100% {{ transform: translateY(6px) rotate(-2deg); }} 50% {{ transform: translateY(-7px) rotate(2deg); }} }}
      @keyframes maw {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(1.08); }} }}
      @keyframes sand {{ 0% {{ transform: translate(0, 0); opacity: 1; }} 100% {{ transform: translate(16px, -20px); opacity: 0; }} }}
      .wr {{ animation: rise 2.0s ease-in-out infinite; }}
      .mw {{ animation: maw 1.2s ease-in-out infinite; }}
      .sn1 {{ animation: sand 1.4s ease-out infinite; }}
      .sn2 {{ animation: sand 1.4s ease-out infinite 0.5s; }}
    </style>
  </defs>
  <rect x="10" y="10" width="254" height="149" fill="#000" />
  <rect x="4" y="4" width="254" height="149" fill="#FF6B00" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="254" height="30" fill="#FFDE00" stroke="#000" stroke-width="3.5" />
  <text x="16" y="24" class="m" font-size="12.5" fill="#000">DUNE // SHAI-HULUD</text>
  <text x="246" y="24" text-anchor="end" class="m" font-size="11" fill="#000">ARRAKIS</text>

  <!-- Twin Moons -->
  <circle cx="220" cy="58" r="14" fill="#FFDE00" stroke="#000" stroke-width="2.5" />
  <circle cx="192" cy="52" r="7" fill="#FFF" stroke="#000" stroke-width="2" />

  <!-- Background Dune -->
  <path d="M6,151 Q70,112 145,126 T256,118 L256,151 Z" fill="#FACC15" stroke="#000" stroke-width="3" />

  <!-- Bursting Shai-Hulud Sandworm -->
  <g transform="translate(110, 102)">
    <g class="wr">
      <!-- Segmented Armored Body -->
      <path d="M-76,44 C-62,0 -26,-38 14,-22 C36,-12 34,24 12,46 Z" fill="#B45309" stroke="#000" stroke-width="3.5" />
      <path d="M-54,32 C-42,6 -22,-14 0,-8" fill="none" stroke="#000" stroke-width="3" />
      <path d="M-38,40 C-28,16 -10,0 10,4" fill="none" stroke="#000" stroke-width="3" />
      <!-- Gaping Concentric Maw with Crystal Teeth -->
      <g transform="translate(16, -8)">
        <g class="mw">
          <circle cx="0" cy="0" r="28" fill="#78350F" stroke="#000" stroke-width="3.5" />
          <circle cx="2" cy="0" r="20" fill="#000" />
          <!-- Radial Crysknife Teeth -->
          <polygon points="2,-20 -2,-10 6,-10" fill="#FFDE00" />
          <polygon points="2,20 -2,10 6,10" fill="#FFDE00" />
          <polygon points="-18,0 -8,-4 -8,4" fill="#FFDE00" />
          <polygon points="22,0 12,-4 12,4" fill="#FFDE00" />
          <polygon points="-12,-14 -4,-6 -10,-4" fill="#FFF" />
          <polygon points="16,-14 8,-6 14,-4" fill="#FFF" />
          <polygon points="-12,14 -4,6 -10,4" fill="#FFF" />
          <polygon points="16,14 8,6 14,4" fill="#FFF" />
        </g>
      </g>
    </g>
  </g>

  <!-- Flying Sand Bursts -->
  <rect x="148" y="106" width="6" height="6" fill="#FFDE00" stroke="#000" stroke-width="1.5" class="sn1" />
  <rect x="164" y="114" width="5" height="5" fill="#FFF" stroke="#000" stroke-width="1.5" class="sn2" />

  <!-- Foreground Dune + Sticker -->
  <path d="M6,151 Q60,130 130,142 T256,136 L256,151 Z" fill="#FFDE00" stroke="#000" stroke-width="3" />
  <rect x="176" y="108" width="72" height="22" fill="#000" />
  <text x="212" y="123" text-anchor="middle" class="m" font-size="10.5" fill="#FFDE00">BLESS MAKER</text>
</svg>
"""

# Harry Potter — Wizard flying on a broomstick across the moon!
FILES["assets/lore/harry-potter.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 165" width="270" height="165">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes fly {{ 0%, 100% {{ transform: translate(-8px, 6px) rotate(-6deg); }} 50% {{ transform: translate(12px, -8px) rotate(-2deg); }} }}
      @keyframes spark {{ 0%, 100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: 0.2; transform: scale(0.4); }} }}
      .fl {{ animation: fly 2.4s ease-in-out infinite; }}
      .sp1 {{ animation: spark 1.1s ease-in-out infinite; }}
      .sp2 {{ animation: spark 1.1s ease-in-out infinite 0.4s; }}
    </style>
  </defs>
  <rect x="10" y="10" width="254" height="149" fill="#000" />
  <rect x="4" y="4" width="254" height="149" fill="#1E1B4B" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="254" height="30" fill="#A855F7" stroke="#000" stroke-width="3.5" />
  <text x="16" y="24" class="m" font-size="12.5" fill="#FFF">HARRY POTTER // NIMBUS</text>

  <!-- Giant Yellow Full Moon -->
  <circle cx="198" cy="88" r="38" fill="#FFDE00" stroke="#000" stroke-width="3.5" />

  <!-- Twinkling Magic Sparks -->
  <g transform="translate(36, 62)"><polygon points="0,-8 2,-2 8,0 2,2 0,8 -2,2 -8,0 -2,-2" fill="#00E5FF" class="sp1" /></g>
  <g transform="translate(56, 114)"><polygon points="0,-7 2,-2 7,0 2,2 0,7 -2,2 -7,0 -2,-2" fill="#FF2E93" class="sp2" /></g>
  <g transform="translate(240, 52)"><polygon points="0,-6 1.5,-1.5 6,0 1.5,1.5 0,6 -1.5,1.5 -6,0 -1.5,-1.5" fill="#A3FF12" class="sp1" /></g>

  <!-- Flying Wizard on Broomstick -->
  <g transform="translate(132, 92)">
    <g class="fl">
      <!-- Magic Trail -->
      <line x1="-84" y1="16" x2="-46" y2="8" stroke="#00E5FF" stroke-width="3" stroke-dasharray="6 4" />
      <line x1="-74" y1="24" x2="-44" y2="14" stroke="#FF2E93" stroke-width="2.5" stroke-dasharray="5 4" />
      <!-- Broom Bristles -->
      <polygon points="-58,8 -34,2 -32,14 -56,22" fill="#FF6B00" stroke="#000" stroke-width="2.5" />
      <line x1="-54" y1="14" x2="-36" y2="8" stroke="#000" stroke-width="2" />
      <!-- Broom Handle -->
      <line x1="-36" y1="8" x2="54" y2="-10" stroke="#92400E" stroke-width="6" stroke-linecap="round" />
      <line x1="-36" y1="8" x2="54" y2="-10" stroke="#000" stroke-width="2" stroke-linecap="round" />
      <!-- Flowing Cloak & Wizard Body -->
      <path d="M-28,6 L4,-18 L18,-8 L-8,12 Z" fill="#111" stroke="#000" stroke-width="2.5" />
      <!-- Scarf (Gryffindor Pop) -->
      <path d="M-8,-6 L10,-14 L4,-4 Z" fill="#FF2E93" stroke="#000" stroke-width="1.5" />
      <!-- Head + Pointed Hat -->
      <circle cx="14" cy="-22" r="9" fill="#FFDE00" stroke="#000" stroke-width="2.5" />
      <polygon points="0,-24 28,-28 12,-46" fill="#111" stroke="#000" stroke-width="2.5" />
      <!-- Wand Tip Glow -->
      <line x1="22" y1="-16" x2="40" y2="-28" stroke="#FFF" stroke-width="2.5" />
      <circle cx="42" cy="-29" r="5" fill="#00E5FF" />
    </g>
  </g>

  <!-- Bottom Lightning Tag -->
  <rect x="14" y="122" width="108" height="22" fill="#FFDE00" stroke="#000" stroke-width="2.5" />
  <text x="68" y="137" text-anchor="middle" class="m" font-size="10.5" fill="#000">⚡ SEEKER</text>
</svg>
"""

# Star Wars — RED vs WHITE Lightsabers actively clashing with sparks!
FILES["assets/lore/star-wars.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 165" width="270" height="165">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes swingRed {{ 0%, 100% {{ transform: rotate(0deg); }} 50% {{ transform: rotate(9deg); }} }}
      @keyframes swingWhite {{ 0%, 100% {{ transform: rotate(0deg); }} 50% {{ transform: rotate(-9deg); }} }}
      @keyframes clash {{ 0%, 100% {{ transform: scale(0.75) rotate(0deg); opacity: 0.7; }} 50% {{ transform: scale(1.3) rotate(25deg); opacity: 1; }} }}
      .sr {{ animation: swingRed 1.1s ease-in-out infinite; }}
      .sw {{ animation: swingWhite 1.1s ease-in-out infinite; }}
      .cl {{ animation: clash 0.55s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="10" y="10" width="254" height="149" fill="#000" />
  <rect x="4" y="4" width="254" height="149" fill="#09090B" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="254" height="30" fill="#FF2E93" stroke="#000" stroke-width="3.5" />
  <text x="16" y="24" class="m" font-size="12.5" fill="#FFF">STAR WARS // RED vs WHITE</text>

  <!-- Starfield Dots -->
  <circle cx="34" cy="56" r="2" fill="#FFF" /><circle cx="236" cy="60" r="2" fill="#FFDE00" />
  <circle cx="52" cy="128" r="1.8" fill="#00E5FF" /><circle cx="218" cy="126" r="2" fill="#FFF" />

  <!-- RED SABER (Left Hilt -> Up Right) -->
  <g transform="translate(76, 126)">
    <g class="sr">
      <line x1="0" y1="0" x2="108" y2="-76" stroke="#FF1E42" stroke-width="14" stroke-linecap="round" opacity="0.45" />
      <line x1="0" y1="0" x2="108" y2="-76" stroke="#FF1E42" stroke-width="8" stroke-linecap="round" />
      <line x1="0" y1="0" x2="108" y2="-76" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" />
      <!-- Hilt -->
      <line x1="-22" y1="15" x2="2" y2="-2" stroke="#A1A1AA" stroke-width="9" stroke-linecap="square" />
      <line x1="-14" y1="9" x2="-6" y2="4" stroke="#000" stroke-width="9" />
    </g>
  </g>

  <!-- WHITE SABER (Right Hilt -> Up Left) -->
  <g transform="translate(190, 126)">
    <g class="sw">
      <line x1="0" y1="0" x2="-108" y2="-76" stroke="#E0F2FE" stroke-width="15" stroke-linecap="round" opacity="0.45" />
      <line x1="0" y1="0" x2="-108" y2="-76" stroke="#FFFFFF" stroke-width="8.5" stroke-linecap="round" />
      <line x1="0" y1="0" x2="-108" y2="-76" stroke="#BAE6FD" stroke-width="2.5" stroke-linecap="round" />
      <!-- Hilt -->
      <line x1="22" y1="15" x2="-2" y2="-2" stroke="#E4E4E7" stroke-width="9" stroke-linecap="square" />
      <line x1="14" y1="9" x2="6" y2="4" stroke="#000" stroke-width="9" />
    </g>
  </g>

  <!-- Clash Energy Explosion at Center -->
  <g transform="translate(133, 86)">
    <g class="cl">
      <polygon points="0,-20 5,-6 20,-8 8,2 18,16 4,8 -6,20 -6,6 -20,4 -6,-4"
        fill="#FFDE00" stroke="#FFF" stroke-width="2" />
      <circle cx="0" cy="0" r="6" fill="#FFF" />
    </g>
  </g>

  <rect x="86" y="124" width="94" height="20" fill="#FFDE00" stroke="#000" stroke-width="2.5" />
  <text x="133" y="138" text-anchor="middle" class="m" font-size="10" fill="#000">DUEL OF FATES</text>
</svg>
"""

# LOTR — Floating One Ring
FILES["assets/lore/lotr.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 165" width="270" height="165">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes rFloat {{ 0%, 100% {{ transform: translateY(0) rotate(-4deg); }} 50% {{ transform: translateY(-8px) rotate(4deg); }} }}
      .rf {{ animation: rFloat 2.6s ease-in-out infinite; }}
    </style>
  </defs>
  <rect x="10" y="10" width="254" height="149" fill="#000" />
  <rect x="4" y="4" width="254" height="149" fill="#A3FF12" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="254" height="30" fill="#FFDE00" stroke="#000" stroke-width="3.5" />
  <text x="16" y="24" class="m" font-size="12.5" fill="#000">LOTR // MIDDLE-EARTH</text>

  <g transform="translate(80, 92)">
    <g class="rf">
      <circle cx="4" cy="4" r="30" fill="none" stroke="#000" stroke-width="14" />
      <circle cx="0" cy="0" r="30" fill="none" stroke="#000" stroke-width="16" />
      <circle cx="0" cy="0" r="30" fill="none" stroke="#FFDE00" stroke-width="9" />
      <circle cx="-20" cy="-20" r="4" fill="#FFF" />
    </g>
  </g>
  <rect x="136" y="64" width="106" height="28" fill="#000" />
  <rect x="132" y="60" width="106" height="28" fill="#FFFFFF" stroke="#000" stroke-width="3" />
  <text x="185" y="79" text-anchor="middle" class="m" font-size="13" fill="#000">MELLON ✦</text>
  <rect x="136" y="102" width="102" height="24" fill="#FF2E93" stroke="#000" stroke-width="2.5" />
  <text x="187" y="118" text-anchor="middle" class="m" font-size="10.5" fill="#FFF">ONE RING</text>
</svg>
"""

# Astronomy — Upgraded Saturn + Orbiting Moon + Twinkling Stars
FILES["assets/lore/astronomy.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 165" width="270" height="165">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes orb {{ from {{ transform: rotate(0deg) translateX(46px) rotate(0deg); }} to {{ transform: rotate(360deg) translateX(46px) rotate(-360deg); }} }}
      @keyframes tw {{ 0%, 100% {{ transform: scale(1); opacity: 1; }} 50% {{ transform: scale(0.35); opacity: 0.3; }} }}
      .mn {{ animation: orb 4.8s linear infinite; }}
      .t1 {{ animation: tw 1.6s ease-in-out infinite; }}
      .t2 {{ animation: tw 2.1s ease-in-out infinite 0.5s; }}
    </style>
  </defs>
  <rect x="10" y="10" width="254" height="149" fill="#000" />
  <rect x="4" y="4" width="254" height="149" fill="#09090B" stroke="#000" stroke-width="3.5" />
  <rect x="4" y="4" width="254" height="30" fill="#00E5FF" stroke="#000" stroke-width="3.5" />
  <text x="16" y="24" class="m" font-size="12.5" fill="#000">ASTRONOMY // DEEP SKY</text>

  <g transform="translate(36, 62)"><polygon points="0,-9 2.5,-2.5 9,0 2.5,2.5 0,9 -2.5,2.5 -9,0 -2.5,-2.5" fill="#FFDE00" class="t1" /></g>
  <g transform="translate(230, 66)"><polygon points="0,-8 2,-2 8,0 2,2 0,8 -2,2 -8,0 -2,-2" fill="#A3FF12" class="t2" /></g>
  <g transform="translate(46, 128)"><polygon points="0,-6 1.5,-1.5 6,0 1.5,1.5 0,6 -1.5,1.5 -6,0 -1.5,-1.5" fill="#FF2E93" class="t2" /></g>

  <g transform="translate(104, 96)">
    <ellipse cx="0" cy="0" rx="46" ry="15" fill="none" stroke="#00E5FF" stroke-width="3.5" transform="rotate(-16)" />
    <circle cx="0" cy="0" r="22" fill="#FFDE00" stroke="#000" stroke-width="3" />
    <path d="M-42,7 A46,15 -16 0,0 44,-7" fill="none" stroke="#00E5FF" stroke-width="4" />
    <circle cx="0" cy="0" r="6" fill="#FF2E93" stroke="#000" stroke-width="2" class="mn" />
  </g>
  <rect x="164" y="88" width="84" height="26" fill="#A3FF12" stroke="#000" stroke-width="2.5" />
  <text x="206" y="106" text-anchor="middle" class="m" font-size="11" fill="#000">XAS TECH ★</text>
  <text x="206" y="132" text-anchor="middle" class="m" font-size="10" fill="#FFF">STARGAZER</text>
</svg>
"""

# ==============================================================================
# 5. ROOTS & CAMPUS (KOLKATA HOWRAH BRIDGE + ST. XAVIER'S COLLEGE)
# ==============================================================================

# Kolkata — Iconic Howrah Bridge over animated Hooghly waves!
FILES["assets/roots/kolkata.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 410 192" width="410" height="192">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      .s {{ font-family: {SANS}; font-weight: 900; }}
      @keyframes waveShift {{ 0%, 100% {{ transform: translateX(-10px); }} 50% {{ transform: translateX(10px); }} }}
      @keyframes sunPulse {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(1.07); }} }}
      .wv {{ animation: waveShift 2.6s ease-in-out infinite; }}
      .sn {{ animation: sunPulse 3.2s ease-in-out infinite; }}
    </style>
    <clipPath id="riverClip"><rect x="6" y="142" width="390" height="38" /></clipPath>
  </defs>

  <rect x="12" y="12" width="394" height="174" fill="#000" />
  <rect x="4" y="4" width="394" height="174" fill="#FF6B00" stroke="#000" stroke-width="4" />
  <rect x="4" y="4" width="394" height="32" fill="#FFDE00" stroke="#000" stroke-width="4" />
  <text x="16" y="25" class="m" font-size="12.5" fill="#000">LOCATION // KOLKATA, INDIA</text>
  <rect x="306" y="10" width="84" height="20" fill="#000" />
  <text x="348" y="24" text-anchor="middle" class="m" font-size="10" fill="#FFDE00">CITY OF JOY</text>

  <!-- Glowing Sunset Over Hooghly -->
  <g transform="translate(200, 128)">
    <g class="sn">
      <circle cx="0" cy="0" r="46" fill="#FFDE00" stroke="#000" stroke-width="3.5" />
    </g>
  </g>

  <!-- Iconic Howrah Bridge Cantilever Steel Truss -->
  <g stroke="#000" stroke-linecap="square" stroke-linejoin="miter">
    <!-- Main Deck -->
    <line x1="12" y1="136" x2="390" y2="136" stroke-width="6" />
    <!-- Two Iconic Cantilever Towers -->
    <polygon points="104,136 112,56 126,56 134,136" fill="#18181B" stroke-width="3.5" />
    <polygon points="268,136 276,56 290,56 298,136" fill="#18181B" stroke-width="3.5" />
    <!-- Top Cantilever Arch Chords -->
    <path d="M18,136 L112,56 L201,88 L290,56 L384,136" fill="none" stroke-width="5" />
    <!-- Steel Truss Diagonals (Left, Center, Right) -->
    <path d="M44,136 L68,94 L88,136 L112,56 M134,136 L158,74 L180,136 L201,88 L222,136 L244,74 L268,136 M290,56 L314,136 L334,94 L358,136"
      fill="none" stroke-width="3" />
    <!-- Vertical Hangers -->
    <line x1="68" y1="94" x2="68" y2="136" stroke-width="2.5" />
    <line x1="158" y1="74" x2="158" y2="136" stroke-width="2.5" />
    <line x1="201" y1="88" x2="201" y2="136" stroke-width="2.5" />
    <line x1="244" y1="74" x2="244" y2="136" stroke-width="2.5" />
    <line x1="334" y1="94" x2="334" y2="136" stroke-width="2.5" />
    <!-- Tower Crossbars -->
    <line x1="108" y1="82" x2="130" y2="82" stroke="#FFDE00" stroke-width="3" />
    <line x1="272" y1="82" x2="294" y2="82" stroke="#FFDE00" stroke-width="3" />
  </g>

  <!-- Animated Hooghly River Waves -->
  <rect x="6" y="140" width="390" height="36" fill="#00E5FF" stroke="#000" stroke-width="3" />
  <g clip-path="url(#riverClip)">
    <g class="wv">
      <path d="M-20,152 Q10,144 40,152 T100,152 T160,152 T220,152 T280,152 T340,152 T400,152 T460,152"
        fill="none" stroke="#000" stroke-width="3" />
      <path d="M-10,164 Q20,156 50,164 T110,164 T170,164 T230,164 T290,164 T350,164 T410,164 T470,164"
        fill="none" stroke="#FFF" stroke-width="2.5" />
    </g>
  </g>

  <!-- Corner Tag -->
  <rect x="16" y="46" width="128" height="22" fill="#000" />
  <rect x="13" y="43" width="128" height="22" fill="#A3FF12" stroke="#000" stroke-width="2.5" />
  <text x="77" y="58" text-anchor="middle" class="m" font-size="10.5" fill="#000">HOWRAH BRIDGE</text>
</svg>
"""

# St. Xavier's College, Kolkata — Iconic Heritage Facade!
FILES["assets/roots/sxc.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 410 192" width="410" height="192">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes starTw {{ 0%, 100% {{ transform: scale(1); opacity: 1; }} 50% {{ transform: scale(0.45); opacity: 0.4; }} }}
      @keyframes flagWave {{ 0%, 100% {{ transform: skewY(0deg); }} 50% {{ transform: skewY(-10deg); }} }}
      .st {{ animation: starTw 1.8s ease-in-out infinite; }}
      .fg {{ animation: flagWave 1.4s ease-in-out infinite; }}
    </style>
  </defs>

  <rect x="12" y="12" width="394" height="174" fill="#000" />
  <rect x="4" y="4" width="394" height="174" fill="#A855F7" stroke="#000" stroke-width="4" />
  <rect x="4" y="4" width="394" height="32" fill="#00E5FF" stroke="#000" stroke-width="4" />
  <text x="16" y="25" class="m" font-size="12.5" fill="#000">COLLEGE // PARK STREET</text>
  <rect x="304" y="10" width="86" height="20" fill="#000" />
  <text x="347" y="24" text-anchor="middle" class="m" font-size="10" fill="#A3FF12">EST. 1860</text>

  <!-- Stars -->
  <g transform="translate(46, 58)"><polygon points="0,-8 2,-2 8,0 2,2 0,8 -2,2 -8,0 -2,-2" fill="#FFDE00" class="st" /></g>
  <g transform="translate(358, 60)"><polygon points="0,-8 2,-2 8,0 2,2 0,8 -2,2 -8,0 -2,-2" fill="#A3FF12" class="st" /></g>

  <!-- Waving Banner Flag on Central Pediment -->
  <line x1="201" y1="42" x2="201" y2="66" stroke="#000" stroke-width="3" />
  <g transform="translate(201, 43)"><g class="fg">
    <polygon points="0,0 28,5 0,12" fill="#FF2E93" stroke="#000" stroke-width="2" />
  </g></g>

  <!-- St. Xavier's Heritage Building Facade -->
  <!-- Main Wings -->
  <rect x="34" y="88" width="334" height="62" fill="#FFF" stroke="#000" stroke-width="3.5" />
  <!-- Roof Cornice -->
  <rect x="26" y="80" width="350" height="10" fill="#FFDE00" stroke="#000" stroke-width="3" />
  <!-- Central Heritage Pediment -->
  <polygon points="146,80 201,54 256,80" fill="#FF2E93" stroke="#000" stroke-width="3.5" />
  <circle cx="201" cy="70" r="6" fill="#FFDE00" stroke="#000" stroke-width="2" />
  <!-- Central Portico -->
  <rect x="156" y="88" width="90" height="62" fill="#FEF08A" stroke="#000" stroke-width="3" />

  <!-- Colonial Arched Windows (Left Wing) -->
  <path d="M52,148 L52,114 A10,10 0 0,1 72,114 L72,148 Z" fill="#18181B" stroke="#000" stroke-width="2.5" />
  <path d="M88,148 L88,114 A10,10 0 0,1 108,114 L108,148 Z" fill="#18181B" stroke="#000" stroke-width="2.5" />
  <path d="M124,148 L124,114 A10,10 0 0,1 144,114 L144,148 Z" fill="#18181B" stroke="#000" stroke-width="2.5" />
  <!-- Grand Central Entrance Arch -->
  <path d="M178,148 L178,110 A23,20 0 0,1 224,110 L224,148 Z" fill="#00E5FF" stroke="#000" stroke-width="3" />
  <!-- Colonial Arched Windows (Right Wing) -->
  <path d="M258,148 L258,114 A10,10 0 0,1 278,114 L278,148 Z" fill="#18181B" stroke="#000" stroke-width="2.5" />
  <path d="M294,148 L294,114 A10,10 0 0,1 314,114 L314,148 Z" fill="#18181B" stroke="#000" stroke-width="2.5" />
  <path d="M330,148 L330,114 A10,10 0 0,1 350,114 L350,148 Z" fill="#18181B" stroke="#000" stroke-width="2.5" />

  <!-- Campus Ground Strip + Nameplate -->
  <rect x="6" y="148" width="390" height="28" fill="#000" />
  <text x="201" y="167" text-anchor="middle" class="m" font-size="12" fill="#FFDE00">ST. XAVIER'S COLLEGE, KOLKATA • B.Sc. CS</text>
</svg>
"""

# ==============================================================================
# 6. SOCIAL MEDIA BUTTONS WITH REAL VECTOR SYMBOLS (AT THE END)
# ==============================================================================
def social_btn(bg: str, title: str, sub: str, icon_svg: str, delay: str = "0s") -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 198 60" width="198" height="60">
  <defs>
    <style>
      .m {{ font-family: {FONT}; font-weight: 900; }}
      @keyframes nudge {{ 0%, 100% {{ transform: translate(0, 0); }} 50% {{ transform: translate(3px, -3px); }} }}
      .ar {{ animation: nudge 1.3s ease-in-out infinite {delay}; }}
    </style>
  </defs>
  <rect x="9" y="9" width="184" height="46" fill="#000" />
  <rect x="3" y="3" width="184" height="46" fill="{bg}" stroke="#000" stroke-width="3.5" />
  <!-- Icon Box -->
  <rect x="11" y="11" width="30" height="30" fill="#000" />
  {icon_svg}
  <text x="50" y="24" class="m" font-size="12.5" fill="#000">{title}</text>
  <text x="50" y="39" class="m" font-size="10.5" fill="#000">{sub}</text>
  <text x="168" y="32" class="m ar" font-size="16" fill="#000">↗</text>
</svg>
"""

FILES["assets/social/linkedin.svg"] = social_btn(
    bg="#00E5FF", title="LINKEDIN", sub="anshumanray25", delay="0s",
    icon_svg="""<text x="26" y="32" text-anchor="middle" class="m" font-size="18" fill="#00E5FF">in</text>"""
)

FILES["assets/social/instagram.svg"] = social_btn(
    bg="#FF2E93", title="INSTAGRAM", sub="@ansray.25", delay="0.2s",
    icon_svg="""
    <rect x="16" y="16" width="20" height="20" rx="5" fill="none" stroke="#FFDE00" stroke-width="2.5" />
    <circle cx="26" cy="26" r="4.5" fill="none" stroke="#FFDE00" stroke-width="2.5" />
    <circle cx="31.5" cy="20.5" r="1.5" fill="#FFDE00" />"""
)

FILES["assets/social/gmail.svg"] = social_btn(
    bg="#FFDE00", title="GMAIL", sub="rayanshuman4", delay="0.4s",
    icon_svg="""
    <rect x="15" y="18" width="22" height="16" fill="none" stroke="#FF2E93" stroke-width="2.5" />
    <polyline points="15,18 26,27 37,18" fill="none" stroke="#FFDE00" stroke-width="2.5" />"""
)

FILES["assets/social/portfolio.svg"] = social_btn(
    bg="#A3FF12", title="PORTFOLIO", sub="LIVE SITE", delay="0.6s",
    icon_svg="""
    <circle cx="26" cy="26" r="10" fill="none" stroke="#A3FF12" stroke-width="2.2" />
    <ellipse cx="26" cy="26" rx="4.5" ry="10" fill="none" stroke="#A3FF12" stroke-width="2" />
    <line x1="16" y1="26" x2="36" y2="26" stroke="#A3FF12" stroke-width="2" />"""
)

# ==============================================================================
# COMPACT, MOBILE-CLEAN README.md
# ==============================================================================
FILES["README.md"] = """<div align="center">

<a href="https://portfolio-beta-mu.vercel.app/">
  <img src="./assets/hero.svg" alt="Pranam! Anshuman Ray" width="100%" />
</a>

<br /><br />

<!-- 01 // LANGUAGES -->
<img src="./assets/headers/languages.svg" alt="Languages" width="100%" />
<p>
  <img src="./assets/lang/rust.svg" width="155" alt="Rust" />
  <img src="./assets/lang/cpp.svg" width="155" alt="C++" />
  <img src="./assets/lang/c.svg" width="155" alt="C" />
  <img src="./assets/lang/python.svg" width="155" alt="Python" />
  <img src="./assets/lang/java.svg" width="155" alt="Java" />
  <img src="./assets/lang/js.svg" width="155" alt="JavaScript" />
  <img src="./assets/lang/bash.svg" width="155" alt="Bash / Fish" />
  <img src="./assets/lang/sql.svg" width="155" alt="SQL" />
</p>

<!-- 02 // FRAMEWORKS & PLATFORMS -->
<img src="./assets/headers/frameworks.svg" alt="Frameworks and Platforms" width="100%" />
<p>
  <img src="./assets/fw/linux.svg" width="155" alt="Linux" />
  <img src="./assets/fw/react.svg" width="155" alt="React" />
  <img src="./assets/fw/tauri.svg" width="155" alt="Tauri v2" />
  <img src="./assets/fw/flutter.svg" width="155" alt="Flutter" />
  <img src="./assets/fw/node.svg" width="155" alt="Node.js" />
  <img src="./assets/fw/svelte.svg" width="155" alt="Svelte 5" />
  <img src="./assets/fw/fastapi.svg" width="155" alt="FastAPI" />
  <img src="./assets/fw/tailwind.svg" width="155" alt="Tailwind CSS" />
</p>

<!-- 03 // TECH INTERESTS -->
<img src="./assets/headers/interests.svg" alt="Tech Interests" width="100%" />
<p>
  <img src="./assets/interests/distro-hopping.svg" width="195" alt="Linux Distro Hopping" />
  <img src="./assets/interests/custom-rom.svg" width="195" alt="Custom ROMs LineageOS GSI" />
  <img src="./assets/interests/exploring-rust.svg" width="195" alt="Exploring Rust" />
  <img src="./assets/interests/opensource.svg" width="195" alt="Open Source Community" />
</p>

<!-- 04 // LORE & COSMOS -->
<img src="./assets/headers/lore.svg" alt="Lore and Cosmos" width="100%" />
<p>
  <img src="./assets/lore/dune.svg" width="255" alt="Dune Shai-Hulud" />
  <img src="./assets/lore/harry-potter.svg" width="255" alt="Harry Potter Flying Broomstick" />
  <img src="./assets/lore/star-wars.svg" width="255" alt="Star Wars Red vs White Lightsabers" />
  <img src="./assets/lore/lotr.svg" width="255" alt="Lord of the Rings" />
  <img src="./assets/lore/astronomy.svg" width="255" alt="Astronomy" />
</p>

<!-- 05 // ROOTS & CAMPUS -->
<img src="./assets/headers/roots.svg" alt="Location and College" width="100%" />
<p>
  <img src="./assets/roots/kolkata.svg" width="390" alt="Kolkata Howrah Bridge" />
  <img src="./assets/roots/sxc.svg" width="390" alt="St. Xavier's College, Kolkata" />
</p>

<!-- 06 // SOCIAL HANDLES -->
<img src="./assets/headers/connect.svg" alt="Find Me Here" width="100%" />
<p>
  <a href="https://www.linkedin.com/in/anshumanray25/"><img src="./assets/social/linkedin.svg" width="186" alt="LinkedIn" /></a>
  <a href="https://www.instagram.com/ansray.25/"><img src="./assets/social/instagram.svg" width="186" alt="Instagram" /></a>
  <a href="mailto:rayanshuman4@gmail.com"><img src="./assets/social/gmail.svg" width="186" alt="Gmail" /></a>
  <a href="https://portfolio-beta-mu.vercel.app/"><img src="./assets/social/portfolio.svg" width="186" alt="Portfolio" /></a>
</p>

</div>
"""


def main() -> None:
    root = Path(".")
    for rel_path, content in FILES.items():
        target = root / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Generated {len(FILES)} files cleanly (README.md + modular animated SVGs in assets/).")


if __name__ == "__main__":
    main()