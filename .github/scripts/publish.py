import json, os, sys, datetime, zoneinfo

today = datetime.datetime.now(zoneinfo.ZoneInfo("Asia/Tehran")).date().isoformat()

with open("texts.json", encoding="utf-8") as f:
    texts = json.load(f)
try:
    with open("daily.json", encoding="utf-8") as f:
        daily = json.load(f)
except Exception:
    daily = []

def out(v):
    p = os.environ.get("GITHUB_OUTPUT")
    if p:
        with open(p, "a") as f:
            f.write("published=%s\n" % v)

if daily and daily[-1]["date"] == today:
    print("Already published today")
    out("false")
    sys.exit(0)

text = texts[len(daily) % len(texts)]
daily.append({"date": today, "text": text})
with open("daily.json", "w", encoding="utf-8") as f:
    json.dump(daily, f, ensure_ascii=False, indent=2)
print("Published:", text)
out("true")