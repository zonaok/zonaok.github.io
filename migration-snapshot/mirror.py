"""One-way, byte-verified mirror. No federation calls and no source workflow activation."""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path, PurePosixPath
ROOT=Path.cwd()
SRC=Path(sys.argv[1]).resolve()
HELPERS={".github/workflows/zonaok-migration-snapshot.yml",".github/workflows/zonaok-parallel-mirror.yml"}
def cmd(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args])
def safe_path(p):
    q=PurePosixPath(p)
    assert not q.is_absolute() and ".." not in q.parts and ".git" not in q.parts
    assert not p.startswith(("preparacio/","migration-snapshot/"))
    return "preparacio/"+p if p.startswith(".github/workflows/") else p
def preserved(p):
    return p in HELPERS or p.startswith("migration-snapshot/") or p.startswith("docs/MIGRACIO-") or p=="docs/ESTRUCTURA-I-MIGRACIO.md"
def tree(root):
    out={}
    for line in cmd(root,"ls-files","--stage","-z").decode().split("\0"):
        if line:
            meta,p=line.split("\t",1); mode,sha,stage=meta.split()
            assert stage=="0" and mode in {"100644","100755"}
            out[p]=(mode,sha)
    return out
def hash_blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
branch=cmd(ROOT,"branch","--show-current").decode().strip()
assert branch in {"migracio-20261226","main"}
revision=cmd(SRC,"rev-parse","HEAD").decode().strip()
oldfile=ROOT/"migration-snapshot/current-manifest.json"
old=json.loads(oldfile.read_text() if oldfile.exists() else (ROOT/"migration-snapshot/source-manifest.json").read_text())
prev={safe_path(e["path"]):(e["mode"],e["sha"]) for e in old["entries"]}
dst=tree(ROOT)
for p,value in prev.items():
    assert dst.get(p)==value, f"Unexpected independent destination change: {p}"
assert all(p in prev or preserved(p) for p in dst), "Unexpected destination file; do not overwrite"
incoming=tree(SRC)
assert len(incoming)>=700 and "index.html" in incoming and "zonaok-tots-partits.json" in incoming
mapping={safe_path(p):p for p in incoming}
assert len(mapping)==len(incoming)
assert not any(preserved(p) for p in mapping), "Source contains reserved migration helper path"
for dstpath,srcpath in mapping.items():
    src=SRC/srcpath
    assert src.is_file() and not src.is_symlink()
    assert hash_blob(src.read_bytes())==incoming[srcpath][1],srcpath
for p in prev.keys()-mapping.keys():
    (ROOT/p).unlink()
for p,q in mapping.items():
    if dst.get(p)==incoming[q]:
        continue
    dest=ROOT/p;dest.parent.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(SRC/q,dest);dest.chmod(0o755 if incoming[q][0]=="100755" else 0o644)
manifest={"source":"carlesjfontanillas-beep/ZonaOK","commit":revision,"entries":[{"path":p,"mode":v[0],"sha":v[1]} for p,v in sorted(incoming.items())]}
oldfile.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")
(ROOT/"migration-snapshot/current.json").write_text(json.dumps({"sourceCommit":revision,"files":len(incoming),"mode":"parallel-v1"},sort_keys=True)+"\n")
subprocess.run(["git","add","-A"],check=True)
idx=tree(ROOT)
assert all(idx[p]==incoming[q] for p,q in mapping.items())
assert all(p in mapping or preserved(p) for p in idx)
assert {p for p in idx if p.startswith(".github/workflows/")}==HELPERS
print(f"Verified mirror of {revision}: {len(incoming)} files, source workflows inactive.")
