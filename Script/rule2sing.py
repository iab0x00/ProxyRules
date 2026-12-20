#!/usr/bin/env python3
"""Convert Surge RULE-SET / DOMAIN-SET text rules to sing-box rule-set source JSON.

Mapping (per Surge manual + sing-box headless rule docs):
  DOMAIN          -> domain
  DOMAIN-SUFFIX   -> domain_suffix (leading dot stripped)
  DOMAIN-KEYWORD  -> domain_keyword
  DOMAIN-WILDCARD -> domain_regex  (* = any chars incl. dots, ? = one char, [] classes)
  DOMAIN-SET line:
      .example.com -> domain_suffix ("example.com", matches root + subdomains)
      example.com  -> domain (exact match only)
  IP-CIDR/IP-CIDR6 -> ip_cidr (no-resolve flag has no sing-box equivalent, dropped)
Known-dropped (no sing-box headless field): USER-AGENT, URL-REGEX, IP-ASN, GEOIP.
Unknown rule types fail the build instead of being silently skipped.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULE_DIR = ROOT / "Rule"
SING_DIR = ROOT / "Sing"

DROP = {"USER-AGENT", "URL-REGEX", "IP-ASN", "GEOIP"}
ORDER = ["domain_suffix", "domain", "domain_keyword", "domain_regex", "ip_cidr"]
SKIP_FILES = {"cn_ip_nr"}  # no-resolve twin of cn_ip; sing-box has no such concept

RE2_META = set(r"\.+()|]{}^$")
INLINE_COMMENT_RE = re.compile(r"\s+(?://|#|;)")


def wildcard_to_regex(pat: str) -> str:
    out, i, n = [], 0, len(pat)
    while i < n:
        c = pat[i]
        if c == "*":
            out.append(".*")
        elif c == "?":
            out.append(".")
        elif c == "[":
            j = i + 1
            if j < n and pat[j] in ("!", "^"):
                j += 1
            if j < n and pat[j] == "]":
                j += 1
            while j < n and pat[j] != "]":
                j += 1
            if j >= n:
                out.append(r"\[")
            else:
                body = pat[i + 1 : j]
                if body.startswith("!"):
                    body = "^" + body[1:]
                out.append(f"[{body}]")
                i = j
        elif c in RE2_META:
            out.append("\\" + c)
        else:
            out.append(c)
        i += 1
    regex = "^" + "".join(out) + "$"
    try:
        re.compile(regex)
    except re.error as exc:
        raise ValueError(f"invalid regex {regex!r} from wildcard {pat!r}: {exc}") from exc
    return regex


def convert(path: Path):
    groups, dropped = {}, []
    with path.open(encoding="utf-8-sig") as fh:
        for lineno, raw in enumerate(fh, 1):
            s = raw.strip()
            if not s or s.startswith(("#", "//", ";")):
                continue
            s = INLINE_COMMENT_RE.split(s, maxsplit=1)[0].strip()
            if not s:
                continue
            if "," not in s:  # DOMAIN-SET entry
                if s.startswith("."):
                    v = s.lstrip(".").lower()
                    if not v:
                        sys.exit(f"empty domain_suffix in {path}:{lineno}: {raw.strip()!r}")
                    groups.setdefault("domain_suffix", []).append(v)
                else:
                    groups.setdefault("domain", []).append(s.lower())
                continue
            parts = [p.strip() for p in s.split(",")]
            t = parts[0].upper()
            v = parts[1] if len(parts) > 1 else ""
            if t in DROP:
                dropped.append(s)
                continue
            if not v:
                sys.exit(f"empty rule value in {path}:{lineno}: {raw.strip()!r}")
            if t == "DOMAIN":
                k, v = "domain", v.lower()
            elif t == "DOMAIN-SUFFIX":
                v = v.lstrip(".").lower()
                if not v:
                    sys.exit(f"empty domain_suffix in {path}:{lineno}: {raw.strip()!r}")
                k = "domain_suffix"
            elif t == "DOMAIN-KEYWORD":
                k, v = "domain_keyword", v.lower()
            elif t == "DOMAIN-WILDCARD":
                try:
                    k, v = "domain_regex", wildcard_to_regex(v.lower())
                except ValueError as exc:
                    sys.exit(f"{exc} in {path}:{lineno}")
            elif t in ("IP-CIDR", "IP-CIDR6"):
                k = "ip_cidr"
            else:
                sys.exit(f"unknown rule type {t!r} in {path}:{lineno}: {s}")
            groups.setdefault(k, []).append(v)
    rule = {k: list(dict.fromkeys(groups[k])) for k in ORDER if k in groups}
    rules = [rule] if rule else []
    return {"version": 3, "rules": rules}, dropped


def main():
    SING_DIR.mkdir(exist_ok=True)
    generated = set()
    for path in sorted(RULE_DIR.glob("*.txt")):
        name = path.stem
        if name in SKIP_FILES:
            continue
        data, dropped = convert(path)
        for d in dropped:
            print(f"drop {name}: {d}")
        if not data["rules"]:
            print(f"skip empty {name}")
            continue
        out_path = SING_DIR / f"{name}.json"
        with out_path.open("w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        generated.add(name)
        print(f"ok {name}")
    # remove generated files whose Rule source was deleted/renamed/emptied
    for path in sorted(SING_DIR.iterdir()):
        if path.suffix in (".json", ".srs") and path.stem not in generated:
            path.unlink()
            print(f"remove stale Sing/{path.name}")


if __name__ == "__main__":
    main()
