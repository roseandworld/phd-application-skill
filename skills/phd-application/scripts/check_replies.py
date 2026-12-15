"""Read-only scan of an IMAP mailbox for replies from professors.

Usage:
    python check_replies.py --config mail.json --contacts contacts.csv [--since 01-Nov-2026]

mail.json:
    {"host": "imap.example.edu", "port": 993, "user": "me@example.edu",
     "secret_file": "path/to/auth_code.txt",
     "folders": ["INBOX", "Junk", "Trash"], "sent_folder": "Sent"}

contacts.csv (header required): name,email
    One row per professor you have written to.

Output: one line per contact with status replied / check-name / auto-reply / bounced / no-reply
(check-name = only the sender's display name matched; open it and confirm by hand),
plus the date and subject of the matching message. Nothing is modified on the server
(BODY.PEEK only) and the secret is never printed.
"""
import argparse
import csv
import email
import email.utils
import imaplib
import json
import re
from email.header import decode_header, make_header

AUTO = re.compile(r"(out of (the )?office|automatic reply|auto.?reply|away from|on leave|vacation)", re.I)
BOUNCE = re.compile(r"(undeliver|delivery status|mail delivery failed|returned mail|failure notice)", re.I)
BATCH = 30


def dec(value):
    try:
        return str(make_header(decode_header(value or "")))
    except Exception:
        return value or ""


def connect(cfg):
    with open(cfg["secret_file"], encoding="utf-8") as f:
        secret = f.readline().rstrip("\r\n")  # whole line: codes may contain $ or other symbols
    m = imaplib.IMAP4_SSL(cfg["host"], cfg.get("port", 993))
    try:  # some providers (e.g. Coremail) require an ID command before login
        imaplib.Commands["ID"] = ("NONAUTH", "AUTH")
        m._simple_command("ID", '("name" "check_replies" "version" "1.0")')
    except Exception:
        pass
    m.login(cfg["user"], secret)
    return m


def fetch_headers(cfg, folder, since):
    """Yield parsed messages (headers + first part of body) from one folder, in batches."""
    m = connect(cfg)
    typ, _ = m.select(f'"{folder}"', readonly=True)
    if typ != "OK":
        m.logout()
        return
    crit = f"SINCE {since}" if since else "ALL"
    _, data = m.uid("SEARCH", None, crit)
    uids = data[0].split()
    m.logout()
    for i in range(0, len(uids), BATCH):
        m = connect(cfg)  # idle connections drop quickly; reconnect per batch
        m.select(f'"{folder}"', readonly=True)
        chunk = b",".join(uids[i:i + BATCH]).decode()
        _, rows = m.uid("FETCH", chunk, "(BODY.PEEK[]<0.40000>)")
        for row in rows:
            if isinstance(row, tuple):
                yield email.message_from_bytes(row[1])
        m.logout()


def body_text(msg):
    parts = msg.walk() if msg.is_multipart() else [msg]
    out = []
    for p in parts:
        if p.get_content_type() == "text/plain":
            try:
                out.append(p.get_payload(decode=True).decode(p.get_content_charset() or "utf-8", "ignore"))
            except Exception:
                pass
    return "\n".join(out)


def sent_ids(cfg, since):
    ids = {}
    for msg in fetch_headers(cfg, cfg["sent_folder"], since):
        mid = (msg.get("Message-ID") or "").strip()
        to = dec(msg.get("To", "")).lower()
        if mid:
            ids[mid] = to
    return ids


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--contacts", required=True)
    ap.add_argument("--since", default="")
    args = ap.parse_args()

    cfg = json.load(open(args.config, encoding="utf-8"))
    contacts = list(csv.DictReader(open(args.contacts, encoding="utf-8-sig")))
    my_ids = sent_ids(cfg, args.since)

    results = {c["email"].lower(): ("no-reply", "", "") for c in contacts}
    for folder in cfg["folders"]:
        for msg in fetch_headers(cfg, folder, args.since):
            raw_from = dec(msg.get("From", ""))
            name, addr = email.utils.parseaddr(raw_from)
            addr, name = addr.lower(), name.lower()
            subject = dec(msg.get("Subject", ""))
            refs = (msg.get("In-Reply-To", "") + " " + msg.get("References", "")).split()
            text = body_text(msg).lower()
            for c in contacts:
                key = c["email"].lower()
                user, _, host = key.partition("@")
                last = c["name"].split()[-1].lower()
                strong = (
                    addr == key
                    or any(r in my_ids and (key in my_ids[r] or f'"{user}" "{host}"' in my_ids[r]) for r in refs)
                    or (c["name"].lower() in text and any(r in my_ids for r in refs))
                )
                weak = bool(last) and last in name  # personal address; common surnames collide
                if not (strong or weak):
                    continue
                if BOUNCE.search(subject):
                    status = "bounced"
                elif AUTO.search(subject):
                    status = "auto-reply"
                else:
                    status = "replied" if strong else "check-name"
                rank = {"no-reply": 0, "check-name": 1, "auto-reply": 1, "bounced": 1, "replied": 2}
                if rank[status] >= rank[results[key][0]]:
                    results[key] = (status, msg.get("Date", ""), f"[{folder}] {subject}")

    for c in contacts:
        status, date, subj = results[c["email"].lower()]
        print(f"{status:10} | {c['name']} <{c['email']}> | {date} | {subj}")


if __name__ == "__main__":
    main()
