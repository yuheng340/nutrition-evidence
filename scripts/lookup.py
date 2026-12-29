"""Read-only discovery of public supplement labels, publications and trials.
Use public, nonidentifying keywords only. No cookies, API credentials or cache.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
import time
from urllib.parse import urlencode

DSLD = "https://api.ods.od.nih.gov/dsld/v9/"
NCBI = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
CT = "https://clinicaltrials.gov/api/v2/studies"


def fetch(endpoint, **params):
    url = endpoint + ("?" + urlencode(params) if params else "")
    data = subprocess.run(["curl", "-q", "--fail", "--silent", "--show-error",
                           "--proto", "=https", "--connect-timeout", "6",
                           "--max-time", "18", "--max-filesize", "8000000", url],
                          capture_output=True, timeout=22)
    if data.returncode:
        raise ValueError("HTTP request failed: " + data.stderr.decode(errors="replace")[:180])
    result = json.loads(data.stdout)
    if not isinstance(result, dict) or result.get("error") or result.get("ERROR"):
        raise ValueError("Service returned an error or unexpected format")
    return result


def labels(q, n):
    data = fetch(DSLD+"search-filter", q=q, size=n)
    hits = data["hits"]
    if isinstance(hits, dict):
        hits = hits["hits"]
    result = []
    for hit in hits[:n]:
        item = hit["_source"]
        uid = str(hit["_id"])
        result.append(dict(id=uid, brand=item.get("brandName"), name=item.get("fullName")
                           or item.get("productName") or item.get("name"),
                           entry=item.get("entryDate"), url="https://dsld.od.nih.gov/label/"+uid))
    return result


def label(q, n):
    if not re.fullmatch("[0-9]{1,9}", q):
        raise ValueError("Only a numeric DSLD label ID is accepted")
    data = fetch(DSLD+"label/"+q)
    if not data.get("ingredientRows") and not data.get("fullName"):
        raise ValueError("Label unavailable or schema changed")
    return [dict(url="https://dsld.od.nih.gov/label/"+q,
                 **{k:data[k] for k in ("fullName","brandName","entryDate","offMarket",
                                        "servingSizes","ingredientRows","statements") if k in data})]


def trials(q, n):
    rows = fetch(CT, **{"query.term":q, "pageSize":n, "countTotal":"true",
                        "fields":"NCTId,BriefTitle,OverallStatus,HasResults"})
    result = []
    for study in rows["studies"]:
        section = study["protocolSection"]
        ident = section["identificationModule"]
        result.append(dict(title=ident["briefTitle"], status=section.get("statusModule",{}).get("overallStatus"),
                           posted=study.get("hasResults"),
                           url="https://clinicaltrials.gov/study/"+ident["nctId"]))
    return result


def pubmed(q, n):
    data = fetch(NCBI+"esearch.fcgi", db="pubmed",term=q,retmode="json",retmax=n)
    search = data["esearchresult"]
    if search.get("errorlist") or search.get("warninglist"):
        print("Check PubMed query translation: " + str(search.get("querytranslation")), file=sys.stderr)
    ids = search["idlist"]
    if not ids:
        return []
    time.sleep(0.4)
    result = fetch(NCBI+"esummary.fcgi", db="pubmed", id=",".join(ids), retmode="json")["result"]
    return [dict(title=result[k]["title"], date=result[k].get("pubdate"),
                 url="https://pubmed.ncbi.nlm.nih.gov/"+k+"/") for k in ids]


SOURCES = {"dsld":labels, "label":label, "trials":trials, "pubmed":pubmed}
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", choices=SOURCES)
    parser.add_argument("term", help="Public label ID, product, strain or research keywords only")
    parser.add_argument("--limit", type=int, default=5, choices=range(1,11))
    args = parser.parse_args()
    q = args.term.strip()
    if not 1 <= len(q) <= 160 or re.search(r"[@/\\\x00-\x1f]|\d{11,}",q):
        parser.error("Use short public keywords only, no URLs or personal data")
    try:
        items = SOURCES[args.source](q, args.limit)
        print(json.dumps(dict(source=args.source, utc=datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
                              notice="候选资料，须打开原文核对。未检出不能证明不存在。", items=items), ensure_ascii=False))
    except (OSError, ValueError, KeyError, IndexError, TypeError, subprocess.TimeoutExpired) as exc:
        sys.exit("Lookup failed, check the official website separately: " + str(exc)[:240])
