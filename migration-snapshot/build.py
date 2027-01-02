"""Produce web-only Pages artifact from pinned, public upstream checkout."""
import json, shutil, subprocess, sys, re
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
src=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
out.mkdir(parents=True,exist_ok=False)
# Build a full temporary snapshot first, exactly as the production Pages source.
full=out.parent/"full-source"
full.mkdir()
with subprocess.Popen(["git","-C",str(src),"archive","HEAD"],stdout=subprocess.PIPE) as proc:
    subprocess.run(["tar","-x","-C",str(full)],stdin=proc.stdout,check=True)
    assert proc.wait()==0
def run(*a):
    subprocess.run(a,cwd=src,check=True)
run("python3","scripts/zonaok_hc_actes_lane.py","--root",str(full),"--compat")
run("python3","scripts/zonaok_agenda_window.py","--source",str(full/"zonaok-tots-partits.json"),"--output",str(full/"zonaok-agenda-setmanes.json"))
run("python3","scripts/zonaok_keeper_catalogue.py","--root",str(full),"--output",str(full/"zonaok-porters-editables.json"))
run("node","scripts/zonaok_jugadors_blocs.cjs",str(full))
root_types={".html",".js",".css",".png",".svg",".json",".webmanifest",".mjs",".shortcut",".ico",".webp",".jpg",".woff2"}
for f in full.iterdir():
    if f.is_file() and f.suffix.lower() in root_types:
        shutil.copy2(f,out/f.name)
routes=["inici","menu","favorits","clubs","jugadors","notificacions","circulars","circulars-fecapa","circulars-rfep","circulars-arc","que-es-zonaok","guia-rapida","privacitat","equips","lligues","classificacions","partits","torneigs","entreno","amistos","alertes","itinerari","preferencies","ajuda","contacte"]
for folder in routes+["esp","ws","vendor","jugadors-blocs"]:
    shutil.copytree(full/folder,out/folder)
# Publish only unsigned public Horta actas referenced by the verified tournament feed.
horta_feed=full/"torneig-horta-2027-detalls.json"
if horta_feed.is_file():
    packet=json.loads(horta_feed.read_text())
    assert packet.get("schema")=="zonaok-horta-details-v1"
    for row in packet.get("rows",[]):
        rel=row.get("actaPath")
        if not rel: continue
        assert row.get("actaRead") is True
        assert re.fullmatch(r"actes-horta-2027/[a-z0-9-]+\.pdf",rel)
        assert rel=="actes-horta-2027/"+row["id"]+".pdf"
        pdf=full/rel
        assert pdf.is_file() and not pdf.is_symlink() and pdf.stat().st_size<=5_000_000
        with pdf.open("rb") as source:
            assert source.read(5)==b"%PDF-"
        dest=out/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(pdf,dest)
(out/"imports").mkdir()
for p in ["jugadors-master.json.gz","jugadors-anys.json","jugadors-maintenance-state.json","hc-import-live-state.json"]:
    shutil.copy2(full/"imports"/p,out/"imports"/p)
# Use local-route fallback during parallel mode; never replicate a provider key from old production.
assert (out/"zonaok-planning-config.js").exists()
class Links(HTMLParser):
    def __init__(self): super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in {"script","img"} and a.get("src"): self.links.append(a["src"])
        if tag=="link" and a.get("href"): self.links.append(a["href"])
screens=["index.html","favorits.html","clubs.html","jugadors.html","notificacions.html","circulars.html","torneigs.html","ajuda.html"]+[r+"/index.html" for r in routes]
for screen in screens:
    p=out/screen; assert p.is_file(),screen
    parser=Links(); parser.feed(p.read_text())
    for href in parser.links:
        u=urlparse(href)
        if u.scheme or u.netloc or not u.path: continue
        local=(out/u.path.lstrip("/") if u.path.startswith("/") else p.parent/unquote(u.path)).resolve()
        assert local.is_relative_to(out) and local.exists(),f"{screen}: {href}"
required=["zonaok-tots-partits.json","zonaok-classificacions.json","zonaok-actes.json","zonaok-porters-editables.json","zonaok-agenda-setmanes.json","esp/agenda.json","esp/actes.json","ws/agenda.json","ws/actes.json","zonaok-clubs.json","zonaok-torneigs-publics.json","zonaok-entrenaments-publics.json","zonaok-circulars.json"]
for name in required:
    assert (out/name).stat().st_size>10,name
    json.loads((out/name).read_text())
assert not any((out/p).exists() for p in [".git",".github","_old","cloudflare","scripts","tests","preparacio","migration-snapshot","private-event-backups"])
revision=subprocess.check_output(["git","-C",str(src),"rev-parse","HEAD"]).decode().strip()
(out/"migration-version.json").write_text(json.dumps({"sourceCommit":revision,"mode":"parallel-v1"},sort_keys=True)+"\n")
(out/".nojekyll").touch()
print(f"Verified web artifact for {revision}: {len(routes)} readable routes and {len(required)} data files.")
