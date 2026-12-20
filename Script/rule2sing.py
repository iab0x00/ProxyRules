#!/usr/bin/env python3
"""Convert Surge RULE-SET / DOMAIN-SET text rules to sing-box rule-set source JSON.

Mapping (per Surge manual + sing-box headless rule docs):
  DOMAIN          -> domain
  DOMAIN-SUFFIX   -> domain_suffix
  DOMAIN-KEYWORD  -> domain_keyword
  DOMAIN-WILDCARD -> domain_regex  (* = any chars incl. dots, ? = one char, [] classes)
  DOMAIN-SET line (.example.com) -> domain_suffix without leading dot
      Surge: .x matches x itself + subdomains.
      sing-box >=1.9: ".x" is literal suffix (subdomains only), "x" is x + subdomains.
  IP-CIDR/IP-CIDR6 -> ip_cidr (no-resolve flag has no sing-box equivalent, dropped)
Known-dropped (no sing-box headless field): USER-AGENT, URL-REGEX, IP-ASN, GEOIP.
Unknown rule types fail the build instead of being silently skipped.
"""
import json, os, re, sys

DROP = {"USER-AGENT", "URL-REGEX", "IP-ASN", "GEOIP"}
ORDER = ["domain_suffix", "domain", "domain_keyword", "domain_regex", "ip_cidr"]
SKIP_FILES = {"cn_ip_nr"}  # no-resolve twin of cn_ip; sing-box has no such concept

def wildcard_to_regex(pat):
    out, i = [], 0
    while i < len(pat):
        c = pat[i]
        if c == "*": out.append(".*")
        elif c == "?": out.append(".")
        elif c == "[":
            j = pat.find("]", i)
            if j == -1: out.append(re.escape(c))
            else: out.append(pat[i:j+1]); i = j
        else: out.append(re.escape(c))
        i += 1
    return "^" + "".join(out) + "$"

def convert(path):
    groups, dropped = {}, []
    for raw in open(path, encoding="utf-8"):
        s = raw.strip()
        if not s or s.startswith(("#", "//", ";")):
            continue
        s = re.split(r"\s+//\s+", s)[0].strip()  # inline comment
        if "," not in s:  # DOMAIN-SET entry
            v = s[1:] if s.startswith(".") else s
            groups.setdefault("domain_suffix", []).append(v.lower())
            continue
        parts = [p.strip() for p in s.split(",")]
        t, v = parts[0].upper(), parts[1]
        if t in DROP:
            dropped.append(s); continue
        if t == "DOMAIN": k, v = "domain", v.lower()
        elif t == "DOMAIN-SUFFIX": k, v = "domain_suffix", v.lower()
        elif t == "DOMAIN-KEYWORD": k, v = "domain_keyword", v.lower()
        elif t == "DOMAIN-WILDCARD": k, v = "domain_regex", wildcard_to_regex(v.lower())
        elif t in ("IP-CIDR", "IP-CIDR6"): k = "ip_cidr"
        else:
            sys.exit(f"unknown rule type {t!r} in {path}: {s}")
        groups.setdefault(k, []).append(v)
    rules = [{k: list(dict.fromkeys(groups[k]))} for k in ORDER if k in groups]
    return {"version": 3, "rules": rules}, dropped

def main():
    os.makedirs("Sing", exist_ok=True)
    for f in sorted(os.listdir("Rule")):
        if not f.endswith(".txt"):
            continue
        name = f[:-4]
        if name in SKIP_FILES:
            continue
        data, dropped = convert(os.path.join("Rule", f))
        for d in dropped:
            print(f"drop {name}: {d}")
        with open(os.path.join("Sing", name + ".json"), "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print(f"ok {name}")
    # remove generated files whose Rule source was deleted/renamed
    expected = {f[:-4] for f in os.listdir("Rule") if f.endswith(".txt")} - SKIP_FILES
    for f in os.listdir("Sing"):
        stem, ext = os.path.splitext(f)
        if ext in (".json", ".srs") and stem not in expected:
            os.remove(os.path.join("Sing", f))
            print(f"remove stale Sing/{f}")

if __name__ == "__main__":
    main()
