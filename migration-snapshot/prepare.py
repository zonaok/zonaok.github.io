"""Prepare an exact, inactive snapshot of the named public source on the staging branch."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import sys
import zipfile

ROOT = Path.cwd()
WORKFLOW = ".github/workflows/zonaok-migration-snapshot.yml"
PREFIX = "ZonaOK-cebb04463e6006dc04964477a68fb9ad6db7628b/"
M = json.loads((ROOT / "migration-snapshot/source-manifest.json").read_text())
assert M["source"] == "carlesjfontanillas-beep/ZonaOK"
assert M["commit"] == "cebb04463e6006dc04964477a68fb9ad6db7628b"
entries = {e["path"]:e for e in M["entries"]}
assert len(entries) == 768 and len(entries) == len(M["entries"])

def target_path(p):
    pth = PurePosixPath(p)
    assert not pth.is_absolute() and ".." not in pth.parts and ".git" not in pth.parts
    return "preparacio/" + p if p.startswith(".github/workflows/") else p

def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def preserve(p):
    return p == WORKFLOW or p.startswith("migration-snapshot/") or p.startswith("docs/MIGRACIO-") or p == "docs/ESTRUCTURA-I-MIGRACIO.md"

def verify_index():
    index = {}
    for item in subprocess.check_output(["git","ls-files","--stage","-z"]).decode().split("\0"):
        if not item:
            continue
        meta,path = item.split("\t", 1)
        mode,sha,stage = meta.split()
        assert stage == "0"
        index[path] = (mode,sha)
    for p,e in entries.items():
        assert index[target_path(p)] == (e["mode"],e["sha"]), p
    allowed = {target_path(p) for p in entries}
    assert all(p in allowed or preserve(p) for p in index)
    assert [p for p in index if p.startswith(".github/workflows/")] == [WORKFLOW]
    print(f"Verified {len(entries)} source blobs and modes, {sum(p.startswith('.github/workflows/') for p in entries)} inactive source workflows.")

def copy():
    assert subprocess.check_output(["git","branch","--show-current"]).decode().strip() == "migracio-20261226"
    with zipfile.ZipFile(os.environ["SOURCE_ZIP"]) as z:
        files = [i for i in z.infolist() if not i.is_dir()]
        assert len(files) == len(entries)
        validated = {}
        for info in files:
            assert info.filename.startswith(PREFIX)
            p = info.filename[len(PREFIX):]
            assert p in entries and p not in validated
            target_path(p)
            data = z.read(info)
            e = entries[p]
            assert len(data) == e["size"] and blob_sha(data) == e["sha"], p
            assert not stat.S_ISLNK(info.external_attr >> 16)
            validated[p] = data
        assert set(validated) == set(entries)
    # This checkout is the dedicated staging branch; its prior main/history remains intact.
    for p in subprocess.check_output(["git","ls-files","-z"]).decode().split("\0"):
        if p and not preserve(p):
            path = ROOT / p
            assert path.is_file() and not path.is_symlink()
            path.unlink()
    for p,data in validated.items():
        dst = ROOT / target_path(p)
        dst.parent.mkdir(parents=True,exist_ok=True)
        dst.write_bytes(data)
        dst.chmod(0o755 if entries[p]["mode"] == "100755" else 0o644)
    print(f"Copied {len(validated)} exact files from the pinned public archive; no source code executed.")

if "--verify-index" in sys.argv:
    verify_index()
else:
    copy()
