"""Offline integrity checks for the manually edited bilingual catalogue."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
docs = {f.name: f.read_text(encoding="utf-8") for f in root.glob("*.md")}
errors = []


def check(ok, msg):
    if not ok:
        errors.append(msg)


def unique_map(pairs, name):
    keys = [key for key, _ in pairs]
    check(len(keys) == len(set(keys)), name + ": repeated ID")
    return dict(pairs)


for name, body in docs.items():
    body = re.sub(r"^```.*?^```", "", body, flags=re.M | re.S)
    for link in re.findall(r"\]\(([^)]+)\)", body):
        if link.startswith(("https://", "http://", "mailto:")):
            continue
        file, _, anchor = link.partition("#")
        file = file or name
        check((root / file).is_file(), f"{name}: missing {file}")
        if anchor:
            check(f'id="{anchor}"' in docs.get(file, ""), f"{name}: missing {link}")

baseline = None
for ext in (".md", ".zh-CN.md"):
    for stem in ("README", "REVIEW", "ACCESS", "INDEX", "WORKFLOWS"):
        check(stem + ext in docs, "Missing " + stem + ext)
    for stem in ("README", "REVIEW", "ACCESS"):
        name = stem + ext
        pattern = r'(k\d{3,}).*?\]\((https://github\.com/[^)]+/SKILL\.md)\)'
        pairs = re.findall(pattern, docs.get(name, ""))
        current = unique_map(pairs, name)
        if baseline is None:
            baseline = current
            check(bool(current), "Empty catalogue")
            check(len(set(current.values())) == len(current), "Duplicate skill URL")
        check(current == baseline, name + ": ID/URL mismatch " + str(
            sorted(k for k in set(current) | set(baseline) if current.get(k) != baseline.get(k))))
        if stem == "README":
            count = len({url.split("/blob/")[0].lower() for url in current.values()})
            check(re.search(fr'{len(current)} (skills|项技能).*?{count} (repositories|个来源仓库)', docs.get(name,'')), name + ": totals")
    sections = re.split(r'<a id="(?:fields|methods|gaps)"></a>', docs.get("INDEX"+ext,""))
    check(len(sections) == 4, "Index structure " + ext)
    for section in sections[1:3]:
        check(set(re.findall(r'#(k\d+)',section)) == set(baseline), "Index coverage "+ext)
        for title, count, content in re.findall(r'^### (.+?) · (\d+)\n+([^\n]+)',section,re.M):
            check(len(set(re.findall(r'#k\d+',content))) == int(count), title + ": group count")
    tutorial = docs.get("WORKFLOWS"+ext,"")
    seq = re.findall(r'<a id="(wf\d+)"></a>', tutorial)
    links = re.findall(r'README(?:\.zh-CN)?\.md#(k\d+)',tutorial)
    check(len(seq)==10 and len(set(seq))==10 and len(links)==30, "Expected 10 tutorials and 30 steps "+ext)
    check(set(links)<=set(baseline), "Unlisted workflow skill "+ext)
    if ext == ".md":
        reference = (seq,links)
    check(reference==(seq,links),"Workflow translation mismatch")
if errors:
    sys.exit("\n".join(errors))
print(f"PASS: {len(baseline)} skills, {len({u.split('/blob/')[0].lower() for u in baseline.values()})} repositories, {len(seq)} workflows, bilingual references")
