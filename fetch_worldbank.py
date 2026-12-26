import csv, json, os, urllib.request, datetime

COUNTRIES = "ETH;KEN;RWA;TZA;UGA"
INDICATORS = ["FP.CPI.TOTL.ZG", "NY.GDP.MKTP.KD.ZG", "FS.AST.PRVT.GD.ZS", "FB.AST.NPER.ZS"]
URL = "https://api.worldbank.org/v2/country/{c}/indicator/{i}?format=json&per_page=1000&date=2010:2024"
OUT_DIR = r"D:\Remote-Jobs\Portfolio\WorldBank_Banking"
today = datetime.date.today().isoformat()
rows = []

for ind in INDICATORS:
    try:
        with urllib.request.urlopen(URL.format(c=COUNTRIES, i=ind), timeout=60) as r:
            data = json.load(r)
    except Exception as e:
        print("FAILED", ind, e)
        continue
    if not isinstance(data, list) or len(data) < 2 or not data[1]:
        print("NO DATA or bad code:", ind, str(data)[:200])
        continue
    n = 0
    for d in data[1]:
        if d.get("value") is None:
            continue
        rows.append([d["country"]["value"], d["countryiso3code"], d["indicator"]["id"],
                     d["indicator"]["value"], int(d["date"]), d["value"], today])
        n += 1
    print(ind, "|", data[1][0]["indicator"]["value"], "|", n, "values")

os.makedirs(OUT_DIR, exist_ok=True)
path = os.path.join(OUT_DIR, "worldbank_data.csv")
with open(path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["country", "country_code", "indicator_code", "indicator_name", "year", "value", "fetched_on"])
    w.writerows(rows)
print("Saved", len(rows), "rows to", path)
