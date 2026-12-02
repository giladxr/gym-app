"""Build the installable app (index.html + sw.js) from src/.

    python3 tools/build.py                 # writes index.html and sw.js at the repo root
    python3 tools/build.py --preview OUT   # also writes a Claude-artifact preview (with example history) to OUT
"""
import hashlib, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
app = (ROOT / "src/app.html").read_text()
pack = (ROOT / "src/pack-data.js").read_text()

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#F6F6F4">
<meta name="description" content="Log your sets on a map of your gym.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="Gym Floor">
<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font-size:14px;-webkit-tap-highlight-color:transparent}img{max-width:100%}</style>
</head>
<body>
"""
TAIL = """
<script>
if('serviceWorker' in navigator){window.addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))}
</script>
</body>
</html>
"""

def body(demo):
    return app.replace("__DEMO__", "true" if demo else "false").replace("__PACK__", pack)

site = HEAD + body(False) + TAIL
(ROOT / "index.html").write_text(site)
version = hashlib.sha1(site.encode()).hexdigest()[:10]
(ROOT / "sw.js").write_text((ROOT / "src/sw.js").read_text().replace("__VERSION__", version))
print("built index.html + sw.js", version)

if "--preview" in sys.argv:
    out = pathlib.Path(sys.argv[sys.argv.index("--preview") + 1])
    out.write_text(body(True))
    print("preview ->", out)
