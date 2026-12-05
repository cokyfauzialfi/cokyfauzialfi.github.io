"""One-off: applies the better-interface findings to v8's page.css (kept for the record)."""
import re, pathlib
p = pathlib.Path(__file__).with_name('page.css')
c = p.read_text(encoding='utf-8')
def rep(a, b):
    global c
    assert a in c, a[:60]
    c = c.replace(a, b)

rep("/* Alir v8 · landing-page-design:", "/* Alir v9 · v8 after a better-interface review (jakubkrehel/skills). Based on landing-page-design:")
# colour: a role token for every literal
rep("  --ok: #17673f; --ok-soft: #e4f3ea; --bad: #a3271b; --bad-soft: #fbe7e4;",
    "  --ok: #17673f; --ok-soft: #e4f3ea; --bad: #a3271b; --bad-soft: #fbe7e4;\n"
    "  --border-strong: #c5cccc; --skeleton-bg: #e9eded; --skeleton-block: #dfe4e4;\n"
    "  --note-bg: #fff4d6; --note-ink: #7a4b00; --focus-on-dark: #7fd4c9;\n"
    "  --hero-ink-start: #000000; --hero-ink-end: #666666; --image-outline: oklch(0 0 0 / 0.1);")
# typography: unitless line-height by role (display 1.1, headings 1.2 to 1.4, body 1.5)
LH = {'heading-1': '1.1', 'heading-2': '1.1', 'heading-3': '1.2', 'heading-4': '1.2', 'heading-5': '1.3', 'heading-6': '1.4',
      'title-1': '1.4', 'title-2': '1.5', 'title-3': '1.5', 'title-4': '1.45', 'title-5': '1.35',
      'body-1': '1.5', 'body-2': '1.5', 'body-3': '1.5', 'body-4': '1.5', 'body-5': '1.5', 'body-6': '1.5', 'body-7': '1.5',
      'button-lg': '1.5', 'button-md': '1.5', 'button-sm': '1.45', 'button-xsm': '1.35',
      'caption-1': '1.45', 'caption-2': '1.45', 'caption-3': '1.35', 'caption-4': '1.35', 'caption-5': '1.35'}
for k, v in LH.items():
    c, n = re.subn(r'(?m)^(\.' + k + r' \{ font-size: [0-9.]+rem; line-height: )[0-9.]+(?:rem)?;', r'\g<1>' + v + ';', c)
    assert n == 1, (k, n)
rep("font-size: 1rem; line-height: 1.5rem; font-synthesis: none; -webkit-font-smoothing: antialiased; }",
    "font-size: 1rem; line-height: 1.5; -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; }")
rep("p, li { text-wrap: pretty; }", "p, li { text-wrap: pretty; }\nmain p, .doc li { max-width: 60ch; }   /* a 60 to 75 character measure */")
# ui: hover styling only where the pointer can hover
hovers = [".btn:hover { transform: translateY(-1px); }\n", ".btn--primary:hover { background: var(--accent-hover); }\n",
          ".btn--ghost:hover { background: var(--surface); }\n", ".link:hover .icon { transform: translateX(var(--spacing-50)); }\n",
          ".nav__link:hover, .nav__lang:hover { background: var(--surface); color: var(--ink); }\n",
          ".field input:hover { border-color: #c5cccc; }\n", ".seg__btn:hover { color: var(--ink); }\n",
          ".footer__links a:hover { color: var(--dark-ink); }\n"]
for a in hovers:
    rep(a, "")
c += """
/* ---- hover styling only where the pointer can hover (better-ui) ---- */
@media (hover: hover) {
  .btn:hover { transform: translateY(-1px); }
  .btn--primary:hover { background: var(--accent-hover); }
  .btn--ghost:hover { background: var(--surface); }
  .link:hover .icon { transform: translateX(var(--spacing-50)); }
  .nav__link:hover, .nav__lang:hover { background: var(--surface); color: var(--ink); }
  .field input:hover { border-color: var(--border-strong); }
  .seg__btn:hover { color: var(--ink); }
  .footer__links a:hover { color: var(--dark-ink); }
}
.btn, .seg__btn, .nav__toggle, .nav__link, .nav__lang, .menu__link { -webkit-tap-highlight-color: transparent; }
"""
# ui: the skeleton only while the script is there to remove it; a hairline outline on screenshots
rep(".shot { position: relative; overflow: hidden; border-radius: var(--rounded-lg); background: #e9eded; }",
    ".shot { position: relative; overflow: hidden; border-radius: var(--rounded-lg); background: var(--skeleton-bg); }")
rep(".shot img { width: 100%; opacity: 1; transition: opacity 500ms var(--ease); }",
    ".shot img { width: 100%; opacity: 1; border-radius: inherit; outline: 1px solid var(--image-outline); outline-offset: -1px; transition: opacity 500ms var(--ease); }")
rep(".shot.is-loading img { opacity: 0; }", ".js .shot.is-loading img { opacity: 0; }")
rep(".shot.is-loading::after { content: \"\"; position: absolute; inset: var(--spacing-300); border-radius: var(--rounded-md); background:\n  #dfe4e4; opacity: .6; animation: pulse 1400ms var(--ease) infinite alternate; }",
    ".js .shot.is-loading::after { content: \"\"; position: absolute; inset: var(--spacing-300); border-radius: var(--rounded-md); background: var(--skeleton-block); opacity: .6; animation: pulse 1400ms linear infinite alternate; }")
rep("background: linear-gradient(90deg, #000000, #666666);", "background: linear-gradient(90deg, var(--hero-ink-start), var(--hero-ink-end));")
rep(".ph { padding: 0 var(--spacing-50); border-radius: var(--rounded-md); background: #fff4d6; color: #7a4b00;",
    ".ph { padding: 0 var(--spacing-50); border-radius: var(--rounded-md); background: var(--note-bg); color: var(--note-ink);")
rep(".footer :focus-visible { outline-color: #7fd4c9; }", ".footer :focus-visible { outline-color: var(--focus-on-dark); }")
# motion and ui: the phone menu closes faster than it opens, and its scroll stays inside it
rep(".menu { position: fixed; inset: 0; z-index: 40;", ".menu { position: fixed; inset: 0; z-index: 40; overflow-y: auto; overscroll-behavior: contain;")
rep(".menu.is-open { opacity: 1; }", ".menu.is-open { opacity: 1; }\n.menu:not(.is-open) { transition-duration: 200ms; }\n.menu:not(.is-open) .menu__link { transition-duration: 150ms; transition-delay: 0ms; }")
# typography on a phone: 16px inputs, unitless overrides
rep("  .hero .heading-1 { font-size: 2.25rem; line-height: 2.5rem; }            /* Heading 3 on a phone */",
    "  .hero .heading-1 { font-size: 2.25rem; line-height: 1.1; }              /* Heading 3 size on a phone */\n"
    "  .field input { font-size: 1rem; }                                        /* 16px, so iOS does not zoom */")
rep("  .heading-2 { font-size: 1.875rem; line-height: 2.25rem; }               /* Heading 4 on a phone */",
    "  .heading-2 { font-size: 1.875rem; line-height: 1.2; }                   /* Heading 4 size on a phone */")
rep("  .hero__sub.body-7 { font-size: 1rem; line-height: 1.5rem; }            /* Body 3 on a phone */",
    "  .hero__sub.body-7 { font-size: 1rem; }                                   /* Body 3 size on a phone */")
rep("color: var(--ink); font-size: .75rem; line-height: 1rem; font-weight: 600; }",
    "color: var(--ink); font-size: .75rem; line-height: 1; font-weight: 600; font-variant-numeric: tabular-nums; }")
p.write_text(c, encoding='utf-8')
left = re.findall(r'line-height: [0-9.]+rem|#[0-9a-fA-F]{6}', c)
print('left:', left)
