"""Fetch the newest data-YYYYMMDD-HHMM.json from a public Google Drive folder and write it to data.json.

Fails the job (exit 1) only when nothing usable can be fetched; leaves data.json untouched
when the newest Drive file is not newer than the current one.
"""
import html
import json
import os
import re
import sys
import urllib.request

FOLDER = os.environ["DRIVE_FOLDER_ID"]
UA = {"User-Agent": "Mozilla/5.0 (cyber-threat-brief sync)"}
MAX_BYTES = 5 * 1024 * 1024
REQUIRED = ["date", "generated", "headline", "queue", "timeline", "news", "feeds"]
NAME_RE = re.compile(r"^data-(\d{8})-(\d{4})\.json$")


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("response too large")
    return data


def list_folder():
    page = get(f"https://drive.google.com/embeddedfolderview?id={FOLDER}").decode("utf-8", "replace")
    files = {}
    # Each entry: <a href="https://drive.google.com/file/d/<ID>/view..."> ... <div class="flip-entry-title">NAME</div>
    for m in re.finditer(r'href="https://drive\.google\.com/file/d/([A-Za-z0-9_-]+)/[^"]*".*?flip-entry-title">([^<]+)<', page, re.S):
        fid, name = m.group(1), html.unescape(m.group(2)).strip()
        if NAME_RE.match(name):
            files[name] = fid
    return files


def download(fid):
    for url in (f"https://drive.usercontent.google.com/download?id={fid}&export=download",
                f"https://drive.google.com/uc?export=download&id={fid}"):
        try:
            raw = get(url)
            return json.loads(raw.decode("utf-8"))
        except Exception as e:  # try the next URL
            print(f"  {url}: {type(e).__name__}: {e}")
    raise RuntimeError(f"could not download file {fid}")


def valid(d):
    if not isinstance(d, dict):
        return "not an object"
    missing = [k for k in REQUIRED if k not in d]
    if missing:
        return f"missing keys {missing}"
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(d["date"])):
        return "bad date"
    for k in ("queue", "timeline", "news", "feeds"):
        if not isinstance(d[k], list):
            return f"{k} is not a list"
    return None


def main():
    files = list_folder()
    if not files:
        print("No data-YYYYMMDD-HHMM.json files found in the Drive folder listing.")
        sys.exit(1)
    newest = max(files)
    print(f"Newest Drive file: {newest} ({files[newest]})")
    d = download(files[newest])
    err = valid(d)
    if err:
        print(f"Rejected {newest}: {err}")
        sys.exit(1)

    try:
        cur = json.load(open("data.json", encoding="utf-8"))
    except Exception:
        cur = {}
    if cur.get("generated") == d.get("generated"):
        print("Already up to date:", d["generated"])
        return
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print("Updated data.json to", d["generated"])


if __name__ == "__main__":
    main()
