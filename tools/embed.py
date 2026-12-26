"""Generate the flash-resident, network-independent UI (PlatformIO prebuild or standalone)."""
from pathlib import Path

def embed(root):
    out=root/'firmware/include/web_embedded.h'
    html=(root/'web/index.html').read_text()
    css=(root/'web/style.css').read_text(); js=(root/'web/app.js').read_text()
    html=html.replace('<link rel="manifest" href="manifest.webmanifest">','').replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>').replace('<script src="app.js" defer></script>','<script>'+js+'</script>')
    assert ')BRICKUI"' not in html
    out.write_text('#pragma once\nstatic const char WEB_UI[] PROGMEM = R"BRICKUI('+html+')BRICKUI";\n')
try:
    Import('env')
except NameError:
    if __name__=='__main__': embed(Path(__file__).resolve().parents[1])
else:
    embed(Path(env['PROJECT_DIR']).parent)
