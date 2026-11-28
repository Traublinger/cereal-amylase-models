"""Repeat the documented research-package checks in an isolated temporary copy.

Requires the separate original archive with the SHA-256 recorded in the
correction bundle. Never executes an unverified substituted archive.
"""
from pathlib import Path
import argparse, hashlib, json, shutil, subprocess, sys, tempfile, zipfile

ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('--archive',type=Path,required=True)
ap.add_argument('--report-dir',type=Path,default=ROOT/'qa')
args=ap.parse_args()
name='Getreideamylasen_Rechenpaket_Fassung36_Arbeitsstand.zip'
source=next(x for x in json.loads((ROOT/'nachweise/QUELLDATEIEN_SHA256.json').read_text()) if x['name']==name)
assert args.archive.is_file(), 'Original research archive required.'
assert args.archive.stat().st_size==source['bytes'], 'Archive size differs.'
with args.archive.open('rb') as handle:
    assert hashlib.file_digest(handle,'sha256').hexdigest()==source['sha256'], 'Archive SHA-256 differs.'
args.report_dir.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(prefix='staerke_gegenpruefung_') as directory:
    tmp=Path(directory).resolve()
    with zipfile.ZipFile(args.archive) as z:
        for item in z.infolist():
            assert (tmp/item.filename).resolve().is_relative_to(tmp), 'Invalid archive path.'
        z.extractall(tmp)
    work=tmp/'Getreideamylasen_Arbeitsmaterial'
    assert work.is_dir()
    for script,source_json,target in [
        ('abnahme_rechnen.py','Rechenabnahme.json','RECHENABNAHME_NEU.json'),
        ('formeln_und_tabellen.py','Formel_und_Tabellenabnahme.json','FORMEL_TABELLEN_ABNAHME_NEU.json'),
    ]:
        run=subprocess.run([sys.executable,str(work/'schlussfassung36'/script)],cwd=work,text=True,capture_output=True)
        (args.report_dir/(script+'.lauf.txt')).write_text(run.stdout+'\n'+run.stderr)
        assert run.returncode==0, f'{script} failed: see run log.'
        original=work/'schlussfassung36'/source_json
        report=json.loads(original.read_text())
        assert report['status']=='PASS'
        shutil.copyfile(original,args.report_dir/target)
        print(script,report['status'],flush=True)
