#!/usr/bin/env python3
"""Pre-push privacy scan for the public slovak-genealogy-skill repo.

Detects secrets and personal-data signals (emails, tokens, passwords,
home-directory paths, cookie/session values). It intentionally does NOT
embed any family surname denylist: such a list would itself leak the
research targets of a private family. Run it before every push:

    python3 scripts/check_no_personal_data.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv"}
SKIP_FILES = {Path(__file__).name}  # this script contains the patterns

# Institutional archive emails are public; allow minv.sk / vs.sk domains.
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PATTERNS = {
    "github_token": re.compile(r"(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}"),
    "github_pat": re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    "aws_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "private_key": re.compile(r"BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY"),
    "password_assignment": re.compile(
        r"""(?i)\b(passw(or)?d|passwd|heslo)\s*[:=]\s*["'][^"'\s]{4,}"""),
    "home_path": re.compile(r"/home/[A-Za-z0-9_.-]+/"),
    "cookie_value": re.compile(r"(?i)\b(fssessionid|tassessionid)\s*[:=]\s*[^\s;]{8,}"),
    "bearer_token": re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._-]{20,}"),
    # JWTs (Keycloak / DIKDA) — header.payload.signature, header starts eyJ.
    "jwt": re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    # Generic secret assignments with a quoted value (api_key = "..." etc.).
    # Excludes flag names (--token-file) and file reads (token = open(...)).
    "secret_assignment": re.compile(
        r"""(?i)\b(api[_-]?key|secret|access[_-]?token|client[_-]?secret)\s*[:=]\s*["'][^"'\s]{8,}"""),
}


def main() -> int:
    hits = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or path in SKIP_FILES:
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for name, rx in PATTERNS.items():
            for m in rx.finditer(text):
                hits.append((path.relative_to(ROOT), name, m.group(0)[:24] + "…"))
        for m in EMAIL_RE.finditer(text):
            # Only public institutional addresses are allowed (archives etc.).
            if not m.group(0).lower().split("@", 1)[1].endswith(
                ("minv.sk", "vs.sk", "skgeodesy.sk", "mo.gov.cz", "vhu.sk", "mil.sk")
            ):
                hits.append((path.relative_to(ROOT), "non_institutional_email", m.group(0)[:24] + "…"))
    if hits:
        print("BLOCKED: possible personal/secret data found:")
        for rel, name, snippet in hits:
            print(f"  {rel}: {name}: {snippet}")
        return 1
    print("OK: no secrets / personal-data patterns found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
