#!/usr/bin/env python3
"""Find what you keep asking AI for, from a chat export, without printing your chats.

Export your conversation history from your assistant's settings and point this
tool at the conversations JSON file. By default it reads conversation TITLES
and DATES only. With --openers it also reads the first few words of the first
message you typed in each conversation, to find requests you retype often.
It never prints a message body and never reads the assistant's replies.

Usage:
    python3 chats.py conversations.json
    python3 chats.py conversations.json --openers --out chat-patterns.md

A request you have typed five times is a saved prompt waiting to be written.
A topic with twenty conversations is a Project waiting to be set up.

Export formats change. This reader handles the two layouts it was tested on
with synthetic fixtures (a list of conversations with "name" or "title") and
reports INCONCLUSIVE when it does not recognise the file.
Stdlib only. Reads one file. Writes only with --out.
"""
import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone

STOP = set("""a an and are as at be but by for from how i in is it me my of on or our so that the this to
we what with you your can do does help please need want make write create new about into using use
vs get have has will would should could chat conversation untitled question""".split())
OPENER_WORDS = 7


def title_of(conv):
    return str(conv.get("name") or conv.get("title") or "").strip()


def when(conv):
    raw = conv.get("created_at") or conv.get("create_time") or conv.get("updated_at")
    if raw is None:
        return None
    try:
        if isinstance(raw, (int, float)):
            return datetime.fromtimestamp(raw, tz=timezone.utc)
        return datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except (ValueError, OSError):
        return None


def first_user_text(conv):
    """First thing the person typed. Handles a flat message list and a node mapping."""
    for msg in conv.get("chat_messages") or conv.get("messages") or []:
        if str(msg.get("sender") or msg.get("role") or "").lower() in ("human", "user"):
            text = msg.get("text") or msg.get("content") or ""
            if isinstance(text, list):
                text = " ".join(str(p.get("text", "")) if isinstance(p, dict) else str(p) for p in text)
            return str(text)
    mapping = conv.get("mapping")
    if isinstance(mapping, dict):
        nodes = [n.get("message") for n in mapping.values() if isinstance(n, dict) and n.get("message")]
        nodes.sort(key=lambda m: m.get("create_time") or 0)
        for msg in nodes:
            if (msg.get("author") or {}).get("role") == "user":
                parts = (msg.get("content") or {}).get("parts") or []
                return " ".join(p for p in parts if isinstance(p, str))
    return ""


def opener(text):
    words = re.findall(r"[a-z']+", text.lower())[:OPENER_WORDS]
    return " ".join(words) if len(words) >= 4 else ""


def keywords(title):
    return [w for w in re.findall(r"[a-z][a-z'-]+", title.lower()) if w not in STOP and len(w) > 2]


def analyse(convs, use_openers=False):
    months, words, pairs, openers = Counter(), Counter(), Counter(), Counter()
    titled = 0
    for conv in convs:
        if not isinstance(conv, dict):
            continue
        title = title_of(conv)
        stamp = when(conv)
        if stamp:
            months[stamp.strftime("%Y-%m")] += 1
        if title:
            titled += 1
            ks = keywords(title)
            words.update(set(ks))
            pairs.update(" ".join(p) for p in zip(ks, ks[1:]))
        if use_openers:
            o = opener(first_user_text(conv))
            if o:
                openers[o] += 1
    return {"count": len(convs), "titled": titled, "months": months, "words": words,
            "pairs": pairs, "openers": openers, "use_openers": use_openers}


def render(result):
    out = ["# Chat history patterns", "",
           f"Conversations: {result['count']}. With a title: {result['titled']}. "
           "Titles and dates only" + (", plus the first seven words of your first message." if result["use_openers"] else "."),
           ""]
    if result["count"] == 0 or (result["titled"] == 0 and not result["openers"]):
        out += ["Nothing recognisable was found in this file. Result: INCONCLUSIVE.",
                "Check that this is the conversations file from your export.", ""]
        return "\n".join(out)
    if result["months"]:
        out += ["## Conversations by month", "", "| Month | Conversations |", "| --- | --- |"]
        out += [f"| {m} | {n} |" for m, n in sorted(result["months"].items())]
        out.append("")
    topics = [(w, n) for w, n in result["pairs"].most_common(15) if n >= 3]
    singles = [(w, n) for w, n in result["words"].most_common(20) if n >= 3]
    out += ["## Topics you return to", "",
            "A topic with many conversations is a candidate for a Project with its background saved once.", "",
            "| Topic | Conversations | Evidence |", "| --- | --- | --- |"]
    out += [f"| {w} | {n} | VERIFIED |" for w, n in topics + singles] or ["| none found three or more times | 0 | INCONCLUSIVE |"]
    out.append("")
    if result["use_openers"]:
        repeats = [(o, n) for o, n in result["openers"].most_common(15) if n >= 3]
        out += ["## Requests you retype", "",
                "An opening you have typed three or more times is a candidate for a saved prompt or a skill.", "",
                "| First words | Times | Evidence |", "| --- | --- | --- |"]
        out += [f"| {o} ... | {n} | VERIFIED |" for o, n in repeats] or ["| none found three or more times | 0 | INCONCLUSIVE |"]
        out.append("")
    out += ["Counts are VERIFIED from the export. What they mean for your work is your call. "
            "Add the ones that matter to your task inventory.", ""]
    return "\n".join(out)


def load(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    if isinstance(data, dict):
        data = data.get("conversations") or data.get("items") or []
    if not isinstance(data, list):
        raise ValueError("expected a list of conversations")
    return data


def main(argv=None):
    ap = argparse.ArgumentParser(description="Find repeated topics and requests in a chat export.")
    ap.add_argument("export", help="conversations JSON file from your chat export")
    ap.add_argument("--openers", action="store_true", help="also read the first seven words you typed in each chat")
    ap.add_argument("--out", help="write the markdown report here")
    args = ap.parse_args(argv)
    try:
        result = analyse(load(args.export), args.openers)
    except (ValueError, OSError, json.JSONDecodeError) as err:
        print(f"Could not read the export: {err}", file=sys.stderr)
        return 2
    text = render(result)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(text)
        print(f"Wrote {args.out}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
