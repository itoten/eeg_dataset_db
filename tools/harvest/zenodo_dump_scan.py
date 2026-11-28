"""Find EEG dataset records in Zenodo's monthly dump that the earlier searches did not return.

Usage: python3 tools/harvest/zenodo_dump_scan.py [DUMP]   (default cache/zenodo/dump/records-json.tar.gz)

Reads the dump (zenodo_dump.py) as a stream; no request is sent. A record is a candidate when it is a
dataset whose title, description or keywords contain one of the terms zenodo_search.py searched for,
and neither it nor its concept record is in cache/candidates/zenodo.json, cache/zenodo/ or the DB.
Writes cache/candidates/zenodo_dump.json in the form zenodo_register.py reads; that script then fetches
each candidate through zenodo_client and decides from the record's own words.
"""
import csv
import html
import json
import re
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TERMS = re.compile(r"\b(EEG|iEEG|sEEG|ECoG|SSVEP|P300|electroencephalogra\w*|polysomnogra\w*|intracranial EEG|"
                   r"brain[- ]computer interface|motor imagery|event[- ]related potential)s?\b", re.I)


def text(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s or "")).split())


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "cache" / "zenodo" / "dump" / "records-json.tar.gz"
    known = set(json.loads((ROOT / "cache" / "candidates" / "zenodo.json").read_text()))
    known |= {p.stem for p in (ROOT / "cache" / "zenodo").glob("*.json")}
    known |= {d["dataset_id"][7:] for d in csv.DictReader(open(ROOT / "data" / "datasets.csv")) if d["dataset_id"].startswith("zenodo_")}
    found, n = {}, 0
    try:
        with tarfile.open(path, mode="r|gz") as tar:
            for m in tar:
                if not m.isfile():
                    continue
                n += 1
                d = json.loads(tar.extractfile(m).read())
                md = d.get("metadata") or {}
                if (md.get("resource_type") or {}).get("id") != "dataset" or d.get("status") != "published":
                    continue
                rid, concept = str(d.get("id")), str((d.get("parent") or {}).get("id") or "")
                if rid in known or concept in known:
                    continue
                kw = [s.get("subject", "") for s in md.get("subjects") or []]
                hit = TERMS.search(" ".join([md.get("title", ""), text(md.get("description")), *kw]))
                if hit:
                    found[rid] = {"id": int(rid), "title": md.get("title", ""), "conceptrecid": concept,
                                  "publication_date": md.get("publication_date", ""), "query": "dump:" + hit.group(0)}
    except (EOFError, tarfile.ReadError) as e:  # an incomplete file: report what was read
        print("stopped reading:", e, flush=True)
    (ROOT / "cache" / "candidates" / "zenodo_dump.json").write_text(json.dumps(found, ensure_ascii=False, indent=1))
    print(n, "records read;", len(found), "new candidates", flush=True)


if __name__ == "__main__":
    main()
