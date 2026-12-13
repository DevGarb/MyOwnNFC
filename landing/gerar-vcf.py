#!/usr/bin/env python3
"""Gera contato.vcf a partir de config.js (rode sempre que editar o config.js).
Uso: python3 gerar-vcf.py"""
import base64, json, re, sys
from pathlib import Path

here = Path(__file__).resolve().parent
src = (here / "config.js").read_text(encoding="utf-8")
card = json.loads(src[src.index("{"): src.rindex("}") + 1])

def esc(s):
    s = str(s).replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;")
    return s.replace("\n", "\\n")

name = card.get("contactName", card["name"]).strip()  # nome gravado na agenda
parts = name.split()
given, family = (parts[0], " ".join(parts[1:])) if len(parts) > 1 else (name, "")  # 1ª palavra = nome; resto = sobrenome

L = ["BEGIN:VCARD", "VERSION:3.0",
     f"N:{esc(family)};{esc(given)};;;", f"FN:{esc(name)}"]
if card.get("company"): L.append(f"ORG:{esc(card['company'])}")
if card.get("role"): L.append(f"TITLE:{esc(card['role'])}")
if card.get("whatsapp"): L.append("TEL;TYPE=CELL,VOICE,pref:+" + re.sub(r"\D", "", card["whatsapp"]))
if card.get("email"): L.append(f"EMAIL;TYPE=INTERNET,WORK:{card['email']}")
if card.get("website"): L.append(f"URL:{card['website']}")
for s in card.get("socials", []): L.append(f"URL;TYPE={esc(s.get('label', s['type']))}:{s['url']}")
if card.get("bio"): L.append(f"NOTE:{esc(card['bio'])}")

photo = here / card.get("photo", "")
if photo.is_file():
    if photo.stat().st_size > 300_000:
        print("AVISO: foto > 300 KB, não embutida no .vcf (reduza a imagem).", file=sys.stderr)
    else:
        kind = "PNG" if photo.suffix.lower() == ".png" else "JPEG"
        b64 = base64.b64encode(photo.read_bytes()).decode()
        L.append(f"PHOTO;ENCODING=b;TYPE={kind}:{b64}")
L.append("END:VCARD")

# Dobra de linhas (RFC 6350: 75 octetos) e CRLF
out = []
for line in L:
    while len(line) > 75:
        out.append(line[:75]); line = " " + line[75:]
    out.append(line)
(here / "contato.vcf").write_bytes(("\r\n".join(out) + "\r\n").encode("utf-8"))
print("contato.vcf gerado")
