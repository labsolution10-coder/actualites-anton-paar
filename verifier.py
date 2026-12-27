"""Contrôle actualites.json avant publication. Usage : python3 verifier.py"""
import datetime
import json
import re
import sys

data = json.load(open("actualites.json", encoding="utf-8"))
today = datetime.date.today()
errors = []

if data.get("updated") != today.isoformat():
    errors.append(f"updated doit être la date du jour ({today})")

paths = {"es": "/es-es/", "en": "/corp-en/", "fr": "/fr-fr/"}
for lang, path in paths.items():
    items = data.get("items", {}).get(lang, [])
    if not 4 <= len(items) <= 6:
        errors.append(f"{lang} : {len(items)} actualités, il en faut 4 à 6")
    if [i["date"] for i in items] != sorted((i["date"] for i in items), reverse=True):
        errors.append(f"{lang} : ordre, la plus récente d'abord")
    if len({i["url"] for i in items}) != len(items):
        errors.append(f"{lang} : article en double")
    for i in items:
        if set(i) != {"date", "title", "url"}:
            errors.append(f"{lang} : champs attendus date, title, url : {i}")
            continue
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", i["date"]) or i["date"] > today.isoformat():
            errors.append(f"{lang} : date {i['date']}")
        if not 5 <= len(i["title"]) <= 100 or "<" in i["title"]:
            errors.append(f"{lang} : titre {i['title']!r}")
        if not i["url"].startswith("https://www.anton-paar.com" + path):
            errors.append(f"{lang} : lien {i['url']}")

print("\n".join(errors) if errors else "OK")
sys.exit(1 if errors else 0)
