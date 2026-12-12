# -*- coding: utf-8 -*-
from parts import person_symbol, PEOPLE, RED, INK

FILTERS = """
<filter id="f-fiber" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.16 0.55" numOctaves="3" seed="4" result="n1"/>
  <feColorMatrix in="n1" type="matrix" values="0 0 0 0 0.40  0 0 0 0 0.26  0 0 0 0 0.12  1.7 0 0 0 -0.78" result="fib"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="1" seed="11" result="n2"/>
  <feColorMatrix in="n2" type="matrix" values="0 0 0 0 0.97  0 0 0 0 0.88  0 0 0 0 0.70  3.2 0 0 0 -2.2" result="spk"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="31" result="n4"/>
  <feColorMatrix in="n4" type="matrix" values="0 0 0 0 0.2  0 0 0 0 0.12  0 0 0 0 0.05  3.0 0 0 0 -2.25" result="dk"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.0035" numOctaves="2" seed="21" result="n3"/>
  <feColorMatrix in="n3" type="matrix" values="0 0 0 0 0.30  0 0 0 0 0.18  0 0 0 0 0.08  1.5 0 0 0 -0.6" result="mot"/>
  <feMerge result="m"><feMergeNode in="mot"/><feMergeNode in="fib"/><feMergeNode in="dk"/><feMergeNode in="spk"/></feMerge>
  <feComposite in="m" in2="SourceAlpha" operator="in"/>
</filter>
<filter id="f-concrete" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="4" seed="8" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.10  0 0 0 0 0.09  0 0 0 0 0.08  1.8 0 0 0 -0.62" result="a"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="1" seed="3" result="g"/>
  <feColorMatrix in="g" type="matrix" values="0 0 0 0 0.9  0 0 0 0 0.88  0 0 0 0 0.85  2.4 0 0 0 -1.5" result="b"/>
  <feMerge result="m"><feMergeNode in="a"/><feMergeNode in="b"/></feMerge>
  <feComposite in="m" in2="SourceAlpha" operator="in"/>
</filter>
<filter id="f-grain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="5" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.55  0 0 0 0 0.40  0 0 0 0 0.0  2.2 0 0 0 -1.25" result="a"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="2" seed="15" result="n2"/>
  <feColorMatrix in="n2" type="matrix" values="0 0 0 0 1  0 0 0 0 0.95  0 0 0 0 0.6  1.2 0 0 0 -0.52" result="b"/>
  <feMerge result="m"><feMergeNode in="b"/><feMergeNode in="a"/></feMerge>
  <feComposite in="m" in2="SourceAlpha" operator="in"/>
</filter>
<filter id="f-ink" x="-8%" y="-15%" width="116%" height="130%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="7" result="t1"/>
  <feDisplacementMap in="SourceGraphic" in2="t1" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="2" seed="2" result="t2"/>
  <feColorMatrix in="t2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -3.0 0 0 0 2.75" result="holes"/>
  <feComposite in="d" in2="holes" operator="in" result="speck"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.006 0.012" numOctaves="2" seed="9" result="t3"/>
  <feColorMatrix in="t3" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -2.0 0 0 0 2.05" result="load"/>
  <feComposite in="speck" in2="load" operator="in" result="ink"/>
  <feColorMatrix in="ink" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 .92 0"/>
</filter>
<filter id="f-marker" x="-5%" y="-10%" width="110%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency="0.9 0.08" numOctaves="1" seed="4" result="t"/>
  <feColorMatrix in="t" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -2.6 0 0 0 2.45" result="h"/>
  <feComposite in="SourceGraphic" in2="h" operator="in"/>
</filter>
<filter id="f-soft" x="-10%" y="-10%" width="125%" height="130%"><feGaussianBlur stdDeviation="10"/></filter>
<filter id="f-soft2" x="-10%" y="-10%" width="125%" height="130%"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="f-sh" x="-10%" y="-10%" width="130%" height="135%"><feDropShadow dx="22" dy="30" stdDeviation="20" flood-color="#120C08" flood-opacity=".6"/></filter>
<filter id="f-blur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="6"/></filter>
"""

GRADS = """
<linearGradient id="g-kraft" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#DDB37C"/><stop offset=".55" stop-color="#C99A62"/><stop offset="1" stop-color="#AF8049"/></linearGradient>
<linearGradient id="g-kraft-in" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8E6435"/><stop offset="1" stop-color="#6A4824"/></linearGradient>
<linearGradient id="g-flap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E6C08B"/><stop offset="1" stop-color="#BF9058"/></linearGradient>
<linearGradient id="g-boxface" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></linearGradient>
<linearGradient id="g-gloss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".14" stop-color="#fff" stop-opacity=".42"/><stop offset=".3" stop-color="#fff" stop-opacity=".06"/><stop offset=".72" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<linearGradient id="g-label" x1="0" y1="0" x2=".4" y2="1"><stop offset="0" stop-color="#FFFDF7"/><stop offset="1" stop-color="#F3EBDC"/></linearGradient>
<linearGradient id="g-thermal" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E9EAEA"/><stop offset=".08" stop-color="#F9F9F7"/><stop offset=".85" stop-color="#F7F7F5"/><stop offset="1" stop-color="#E2E3E2"/></linearGradient>
<linearGradient id="g-peel" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D9D0BF"/></linearGradient>
<radialGradient id="g-light" cx=".2" cy=".1" r="1.1"><stop offset="0" stop-color="#FFF4E0" stop-opacity=".2"/><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>
<radialGradient id="g-light2" cx=".22" cy=".12" r="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#000" stop-opacity=".16"/></radialGradient>
<linearGradient id="g-steel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9AFB5"/><stop offset=".45" stop-color="#D5D9DD"/><stop offset=".55" stop-color="#8B9198"/><stop offset="1" stop-color="#6E747B"/></linearGradient>
<pattern id="p-flute" width="8" height="6" patternUnits="userSpaceOnUse"><path d="M0 6 Q2 0 4 6 Q6 0 8 6" fill="none" stroke="#E2BE8A" stroke-width="1.4"/></pattern>
<pattern id="p-rib" width="60" height="44" patternUnits="userSpaceOnUse"><rect width="60" height="44" fill="url(#g-steel)"/></pattern>
<linearGradient id="g-chili" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E64A3B"/><stop offset=".5" stop-color="#D62828"/><stop offset="1" stop-color="#9E1B1B"/></linearGradient>
<linearGradient id="g-aisle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E3238"/><stop offset=".6" stop-color="#454A52"/><stop offset="1" stop-color="#5F5A52"/></linearGradient>
<linearGradient id="g-counter" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3E9DA"/><stop offset="1" stop-color="#D9C7AE"/></linearGradient>
<linearGradient id="g-yellow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFDB5C"/><stop offset="1" stop-color="#F5C52B"/></linearGradient>
<linearGradient id="g-cream" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF9F0"/><stop offset="1" stop-color="#F4E9D6"/></linearGradient>
"""

ICONS = """
<symbol id="i-aji" viewBox="0 0 60 120"><path d="M30 26 C46 26 50 44 46 66 C42 90 30 108 16 116 C10 119 8 114 12 108 C22 92 20 70 18 50 C16 34 20 26 30 26Z" fill="url(#g-chili)"/><path d="M38 40 C42 54 40 70 34 84" stroke="#fff" stroke-opacity=".45" stroke-width="4" stroke-linecap="round" fill="none"/><path d="M16 32 Q30 16 46 30 Q30 24 16 32Z" fill="#3FA535"/><path d="M30 24 Q30 8 40 4" stroke="#2E7D27" stroke-width="5" stroke-linecap="round" fill="none"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M12 2.5a9.5 9.5 0 0 0-8.2 14.3L2.6 21.4l4.7-1.2A9.5 9.5 0 1 0 12 2.5z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/><path d="M8.6 7.6c.3-.6.6-.6 1-.6.3 0 .5 0 .7.5l.8 1.9c.1.3 0 .6-.2.8l-.6.7c.5 1.2 1.6 2.3 2.8 2.9l.7-.6c.2-.2.5-.3.8-.2l1.9.9c.4.2.4.4.4.7 0 .9-.9 1.9-2 1.9-2.9 0-6.4-3.4-6.6-6.4 0-.9.2-1.4.3-1.5z" fill="currentColor"/></symbol>
<symbol id="i-heart" viewBox="0 0 24 24"><path d="M12 20.5s-7.5-4.6-9.2-9.3C1.7 8 3.6 4.5 7 4.5c2 0 3.3 1.1 5 3 1.7-1.9 3-3 5-3 3.4 0 5.3 3.5 4.2 6.7-1.7 4.7-9.2 9.3-9.2 9.3z" fill="currentColor"/></symbol>
<symbol id="i-heart-o" viewBox="0 0 24 24"><path d="M12 20.5s-7.5-4.6-9.2-9.3C1.7 8 3.6 4.5 7 4.5c2 0 3.3 1.1 5 3 1.7-1.9 3-3 5-3 3.4 0 5.3 3.5 4.2 6.7-1.7 4.7-9.2 9.3-9.2 9.3z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
<symbol id="i-comment" viewBox="0 0 24 24"><path d="M20.6 16.8A9 9 0 1 0 17 20.3L21.5 21.5Z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
<symbol id="i-send" viewBox="0 0 24 24"><path d="M22 3 9.5 13.2M22 3l-7 18-5.5-7.8L2 9.6Z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
<symbol id="i-save" viewBox="0 0 24 24"><path d="M5.5 3h13v18l-6.5-5.5L5.5 21Z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
<symbol id="i-more" viewBox="0 0 24 24"><circle cx="5" cy="12" r="1.8" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/><circle cx="19" cy="12" r="1.8" fill="currentColor"/></symbol>
<symbol id="i-home" viewBox="0 0 24 24"><path d="M3 10.5 12 3l9 7.5V21h-6v-6H9v6H3Z" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="7" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="m16 16 5.5 5.5" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M12 8v8M8 12h8" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></symbol>
<symbol id="i-reels" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M3 8.5h18M8 3l3 5.5M14 3l3 5.5" stroke="currentColor" stroke-width="1.7"/><path d="M10 11.5v6l5-3Z" fill="currentColor"/></symbol>
<symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M4 21c1-4 4.5-6 8-6s7 2 8 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></symbol>
<symbol id="i-back" viewBox="0 0 24 24"><path d="M15 4 7 12l8 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-signal" viewBox="0 0 20 12"><rect x="0" y="8" width="3.4" height="4" rx="1" fill="currentColor"/><rect x="5.3" y="5.5" width="3.4" height="6.5" rx="1" fill="currentColor"/><rect x="10.6" y="3" width="3.4" height="9" rx="1" fill="currentColor"/><rect x="15.9" y="0" width="3.4" height="12" rx="1" fill="currentColor"/></symbol>
<symbol id="i-wifi" viewBox="0 0 18 12"><path d="M1 4.2a11.5 11.5 0 0 1 16 0M3.8 7a7.4 7.4 0 0 1 10.4 0" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/><circle cx="9" cy="10.2" r="1.6" fill="currentColor"/></symbol>
<symbol id="i-batt" viewBox="0 0 28 13"><rect x=".8" y=".8" width="23" height="11.4" rx="3.2" fill="none" stroke="currentColor" stroke-opacity=".5" stroke-width="1.4"/><rect x="2.6" y="2.6" width="17" height="7.8" rx="1.8" fill="currentColor"/><rect x="25.4" y="4.3" width="1.8" height="4.4" rx=".9" fill="currentColor" fill-opacity=".5"/></symbol>
<symbol id="i-link" viewBox="0 0 24 24"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1.2 1.2M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1.2-1.2" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M7 4.5v15l13-7.5Z" fill="currentColor"/></symbol>
<symbol id="i-pause" viewBox="0 0 24 24"><rect x="5.5" y="4.5" width="4.5" height="15" rx="1.2" fill="currentColor"/><rect x="14" y="4.5" width="4.5" height="15" rx="1.2" fill="currentColor"/></symbol>
<symbol id="i-grid" viewBox="0 0 24 24"><rect x="3" y="3" width="7.5" height="18" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.9"/><rect x="13.5" y="3" width="7.5" height="18" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.9"/></symbol>
<symbol id="i-up" viewBox="0 0 20 28"><path d="M10 2v24M3 9l7-7 7 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M2 26h16" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></symbol>
<symbol id="i-cart" viewBox="0 0 48 48"><path d="M4 8h6l5 24h24l4-16H13" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="18" cy="39" r="3.6" fill="currentColor"/><circle cx="36" cy="39" r="3.6" fill="currentColor"/><rect x="18" y="18" width="9" height="9" fill="currentColor"/><rect x="29" y="20" width="7" height="7" fill="currentColor"/></symbol>
<symbol id="i-box" viewBox="0 0 48 48"><path d="M6 15 24 6l18 9v20l-18 9-18-9Z" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linejoin="round"/><path d="M6 15l18 9 18-9M24 24v20" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linejoin="round"/><path d="M15 10.5l18 9" stroke="currentColor" stroke-width="3.6"/></symbol>
<symbol id="i-cam" viewBox="0 0 24 24"><rect x="2.5" y="6" width="19" height="14" rx="3.5" fill="none" stroke="currentColor" stroke-width="1.9"/><circle cx="12" cy="13" r="3.6" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M8 6l1.6-2.5h4.8L16 6" fill="none" stroke="currentColor" stroke-width="1.9"/></symbol>
<symbol id="i-mic" viewBox="0 0 24 24"><rect x="8.5" y="2.5" width="7" height="12" rx="3.5" fill="currentColor"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3.5" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></symbol>
<symbol id="i-check2" viewBox="0 0 24 14"><path d="M1 7.5 5 11.5 12.5 2.5M9 10.5l1 1 8.5-9" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="i-music" viewBox="0 0 24 24"><path d="M9 18V5l11-2v13" fill="none" stroke="currentColor" stroke-width="1.9"/><circle cx="6.5" cy="18" r="2.6" fill="currentColor"/><circle cx="17.5" cy="16" r="2.6" fill="currentColor"/></symbol>
<symbol id="i-cutter" viewBox="0 0 200 60"><rect x="0" y="14" width="150" height="34" rx="10" fill="#E9B320"/><rect x="0" y="14" width="150" height="10" rx="5" fill="#fff" opacity=".35"/><rect x="14" y="26" width="100" height="10" rx="5" fill="#7A6A20" opacity=".5"/><path d="M146 22 L198 28 L198 34 L146 42Z" fill="#C9CED3"/><path d="M146 22 L198 28 L198 31 L146 30Z" fill="#fff" opacity=".6"/><path d="M160 24 v17 M176 26 v14" stroke="#8C9196" stroke-width="1.5"/></symbol>
<symbol id="lg-aji" viewBox="0 0 117 68" overflow="visible">
  <path d="M0 66 L18 10 H36 L54 66 H39 L36 55 H18 L15 66 Z M22 43 H32 L27 25 Z" fill-rule="evenodd" fill="var(--lg-ink,#16181D)"/>
  <path d="M86 15 V40 Q86 57.5 71 57.5 Q65 57.5 61 52" fill="none" stroke="var(--lg-chili,#D62828)" stroke-width="13" stroke-linecap="round"/>
  <path d="M89.5 20 V36" stroke="var(--lg-shine,#fff)" stroke-opacity=".45" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M77 13.5 Q86 3 95 13.5 Q86 9.5 77 13.5 Z" fill="var(--lg-cal,#3FA535)" stroke="var(--lg-gap,#fff)" stroke-width="1.6" paint-order="stroke"/>
  <path d="M86 7.5 Q86 2 91.5 1" fill="none" stroke="var(--lg-cal,#3FA535)" stroke-width="3" stroke-linecap="round"/>
  <rect x="101" y="10" width="15" height="56" fill="var(--lg-ink,#16181D)"/>
</symbol>
<symbol id="lg-word" viewBox="0 -15 117 84">
  <text x="0.5" y="-5" font-family="Archivo, Arial, sans-serif" font-weight="800" font-size="9.4" textLength="115.5" lengthAdjust="spacingAndGlyphs" fill="var(--lg-top,#D62828)">IMPORTACIONES CHINA</text>
  <use href="#lg-aji" x="0" y="0" width="117" height="68"/>
</symbol>
<symbol id="lg-fav-word" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="7" fill="#D62828"/>
  <path d="M19 10 V20 Q19 26.5 13 26.5 Q10 26.5 8.6 24.3" fill="none" stroke="#fff" stroke-width="5.6" stroke-linecap="round"/>
  <path d="M14.6 9.6 Q19 4.6 23.4 9.6 Q19 7.8 14.6 9.6 Z" fill="#fff"/>
  <path d="M19 6.4 Q19 3.6 21.8 3" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round"/>
</symbol>
"""

def all_defs(extra=""):
    people = "".join(person_symbol(k) for k in PEOPLE)
    return (f'<svg class="defs" width="0" height="0" aria-hidden="true" focusable="false" style="position:absolute;width:0;height:0;overflow:hidden"><defs>{FILTERS}{GRADS}</defs>{ICONS}{people}{extra}</svg>')
