"""Turns playbook.html into the shareable page version (playbook-page.html)."""
import re
h=open('playbook.html').read()
style_new='''<title>TimeLeft Growth Playbook</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600&family=JetBrains+Mono:wght@400&display=swap">
<style>
/* Layout: one reading column; evidence cards for plays; charts and tables scroll inside their own box */
:root{--bg:#f4f6f3;--fg:#16201c;--mut:#5c6964;--card:#ffffff;--line:#dbe2dd;--acc:#1d6b5e;--acc2:#b8741a;--code:#eaf0ec;--on-acc:#ffffff;
--display:"Space Grotesk",system-ui,sans-serif;--body:"Inter",system-ui,sans-serif;--mono:"JetBrains Mono",ui-monospace,Menlo,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f1513;--fg:#e4ebe7;--mut:#94a39d;--card:#17201d;--line:#2a3632;--acc:#4fb3a0;--acc2:#e0a24c;--code:#1d2925;--on-acc:#0f1513;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0f1513;--fg:#e4ebe7;--mut:#94a39d;--card:#17201d;--line:#2a3632;--acc:#4fb3a0;--acc2:#e0a24c;--code:#1d2925;--on-acc:#0f1513;color-scheme:dark}
*{box-sizing:border-box}body{background:var(--bg);color:var(--fg);font:16px/1.6 var(--body);padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
main{max-width:920px;margin:0 auto;padding-block:28px 80px}
h1,h2,h3{font-family:var(--display);text-wrap:balance;line-height:1.2}h1{font-size:clamp(1.7rem,4vw,2.4rem);margin:.2em 0 .4em}
h2{font-size:1.4rem;margin-top:2.4em;border-top:1px solid var(--line);padding-top:1em}h3{font-size:1.1rem}
p,li{max-width:68ch}.sub,.small{color:var(--mut);font-size:.88rem}a{color:var(--acc)}a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.tl{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}.tl div{min-width:0;border-top:3px solid var(--acc);background:var(--card);padding:12px 14px;font-size:.95rem}
.tl b{font-family:var(--display);letter-spacing:.02em}
.play{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px;margin:14px 0}.play h3{margin:0 0 8px;display:flex;gap:10px;align-items:baseline}
.n{background:var(--acc);color:var(--on-acc);border-radius:6px;min-width:28px;height:28px;display:inline-grid;place-items:center;font:700 .9rem var(--display);flex:none}
dl{display:flex;flex-wrap:wrap;gap:4px 18px;margin:0 0 8px;font-size:.85rem}dl div{display:flex;gap:4px}dt{color:var(--mut)}dd{margin:0}
.ev{font-size:.94rem}pre{white-space:pre-wrap;background:var(--code);padding:12px;border-radius:8px;font:.82rem/1.55 var(--mono)}
summary{cursor:pointer;font-weight:600;color:var(--acc)}button.copy{font:600 .85rem var(--body);background:var(--acc);color:var(--on-acc);border:0;border-radius:8px;padding:8px 12px;cursor:pointer;margin-top:6px}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.84rem;line-height:1.45}th,td{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}th{font-family:var(--display)}.num{text-align:right;font-variant-numeric:tabular-nums}
svg{width:100%;height:auto;background:var(--card);border:1px solid var(--line);border-radius:10px}.grid{stroke:var(--line)}.ax{fill:var(--mut);font:11px var(--body)}.lab{fill:var(--fg);font:600 12px var(--body)}
.us{fill:none;stroke:var(--acc);stroke-width:2.5}.fr{fill:none;stroke:var(--acc2);stroke-width:2.5}.pin line{stroke:var(--mut);stroke-dasharray:2 3}.pin circle{fill:var(--mut)}
.legend span{display:inline-block;width:14px;height:3px;margin:0 6px 3px 12px;vertical-align:middle}
figure{margin:16px 0}figcaption{font:600 .95rem var(--display);margin-bottom:6px}.pair{display:grid;grid-template-columns:2fr 1fr;gap:10px}.pair>div{min-width:0}.pair img{max-width:100%;width:100%;border-radius:8px;border:1px solid var(--line)}
@media (max-width:640px){.pair{grid-template-columns:1fr}}
.toggle{float:right;font:.8rem var(--body);background:var(--card);border:1px solid var(--line);color:var(--fg);border-radius:8px;padding:4px 8px;cursor:pointer;margin-left:12px}
</style>'''
h=re.sub(r'(?s)^<!doctype html>.*?</style></head><body>',style_new,h)
h=h.replace('</body></html>','')
h=h.replace("matchMedia('(prefers-color-scheme: dark)').matches))?'light':'dark'\"","matchMedia('(prefers-color-scheme: dark)').matches))?'light':'dark'\" aria-label=\"Switch light or dark theme\"")
open('playbook-page.html','w').write(h); print(len(h)//1024,'KB', h[:60])
