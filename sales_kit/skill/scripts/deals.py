#!/usr/bin/env python3
"""Lead records for the sales kit. Standard library only, no network."""
import argparse, json, os, sys
from datetime import date, timedelta

STAGES = ["new", "contacted", "replied", "meeting", "proposal", "won", "lost"]
ODDS = {"new": 0, "contacted": .05, "replied": .2, "meeting": .4, "proposal": .6, "won": 1, "lost": 0}
CONSENT = {"spain", "germany", "france", "italy", "netherlands", "ireland", "poland",
           "portugal", "sweden", "belgium", "austria", "denmark", "uk", "united kingdom", "canada"}
DIR = os.environ.get("SALES_DIR", "sales")


def load(name, default):
    path = os.path.join(DIR, name)
    if not os.path.exists(path):
        return default
    with open(path) as f:
        return json.load(f)


def save(name, data):
    os.makedirs(DIR, exist_ok=True)
    tmp = os.path.join(DIR, name + ".tmp")
    with open(tmp, "w") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp, os.path.join(DIR, name))


def key(value):
    value = value.strip().lower()
    digits = "".join(c for c in value if c.isdigit())
    return digits if "@" not in value and len(digits) >= 7 else value


def find(leads, name):
    for lead in leads:
        if lead["name"].lower() == name.lower():
            return lead
    sys.exit(f"No lead called {name!r}")


def blocked(lead, stop):
    return any(key(c) in stop for c in [lead["name"], *lead["contacts"]])


def check(lead, leads, stop, today):
    """Reason a first message is not allowed, or None."""
    if blocked(lead, stop):
        return "on the do-not-contact list"
    if lead["country"].lower() in CONSENT and not lead["consent"]:
        return "this country needs consent or a lawful basis first"
    cap = load("project.json", {}).get("daily_new_contacts", 10)
    if sum(1 for x in leads if x.get("first_contact") == today.isoformat()) >= cap:
        return f"daily limit of {cap} new contacts reached"
    return None


def main(argv=None):
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("add"); a.add_argument("name"); a.add_argument("--country", required=True)
    a.add_argument("--source", required=True); a.add_argument("--contact", action="append", default=[])
    a.add_argument("--value", type=float, default=0); a.add_argument("--consent", action="store_true")
    s.add_parser("check").add_argument("name")
    c = s.add_parser("contact"); c.add_argument("name")
    c.add_argument("--contact", required=True); c.add_argument("--source", required=True)
    g = s.add_parser("log"); g.add_argument("name"); g.add_argument("note")
    g.add_argument("--stage", choices=STAGES); g.add_argument("--sent", action="store_true")
    s.add_parser("stop").add_argument("name")
    for c in ("board", "due", "quiet", "forecast"):
        s.add_parser(c)
    args = p.parse_args(argv)
    today = date.today()
    leads = load("leads.json", [])
    stop = set(load("do_not_contact.json", []))

    if args.cmd == "add":
        if any(x["name"].lower() == args.name.lower() for x in leads):
            sys.exit("Already recorded")
        leads.append({"name": args.name, "country": args.country, "source": args.source,
                      "contacts": args.contact, "value": args.value, "consent": args.consent,
                      "stage": "new", "sent": 0, "first_contact": None, "last_sent": None,
                      "won_back": False, "history": []})
        save("leads.json", leads); print("Added")
    elif args.cmd == "check":
        why = check(find(leads, args.name), leads, stop, today)
        print("BLOCKED: " + why if why else "OK")
    elif args.cmd == "contact":
        lead = find(leads, args.name)
        if key(args.contact) not in [key(c) for c in lead["contacts"]]:
            lead["contacts"].append(args.contact)
        lead["history"].append({"date": today.isoformat(), "note": f"{args.contact} from {args.source}"})
        if blocked(lead, stop):
            stop.add(key(args.contact)); save("do_not_contact.json", sorted(stop))
        save("leads.json", leads); print("Saved")
    elif args.cmd == "log":
        lead = find(leads, args.name)
        if args.sent:
            if blocked(lead, stop):
                sys.exit("Refused: on the do-not-contact list")
            lead["sent"] += 1
            lead["last_sent"] = today.isoformat()
            lead["first_contact"] = lead["first_contact"] or today.isoformat()
            if lead["stage"] == "new":
                lead["stage"] = "contacted"
        if args.stage:
            lead["stage"] = args.stage
        lead["history"].append({"date": today.isoformat(), "note": args.note})
        save("leads.json", leads); print("Logged")
    elif args.cmd == "stop":
        lead = find(leads, args.name)
        stop.update(key(c) for c in [lead["name"], *lead["contacts"]])
        lead["stage"] = "lost"
        save("leads.json", leads); save("do_not_contact.json", sorted(stop)); print("Stopped")
    elif args.cmd == "board":
        for stage in STAGES:
            names = [x["name"] for x in leads if x["stage"] == stage]
            print(f"{stage} ({len(names)}): {', '.join(names)}")
    elif args.cmd == "due":
        # Up to 3 follow-ups, 4 days apart, within 30 days of the first message.
        for x in leads:
            if (x["stage"] == "contacted" and x["sent"] < 4 and not blocked(x, stop)
                    and today - date.fromisoformat(x["last_sent"]) >= timedelta(days=4)
                    and today - date.fromisoformat(x["first_contact"]) <= timedelta(days=30)):
                print(f"{x['name']}: follow-up {x['sent']}")
    elif args.cmd == "quiet":
        for x in leads:
            last = x["history"][-1]["date"] if x["history"] else None
            if (last and x["stage"] in ("replied", "meeting", "proposal") and not x["won_back"]
                    and not blocked(x, stop) and today - date.fromisoformat(last) >= timedelta(days=30)):
                print(x["name"])
    elif args.cmd == "forecast":
        live = [x for x in leads if x["stage"] not in ("won", "lost")]
        won = sum(x["value"] for x in leads if x["stage"] == "won")
        print(f"won: {won:.0f}")
        print(f"likely: {won + sum(x['value'] * ODDS[x['stage']] for x in live):.0f}")
        print(f"best case: {won + sum(x['value'] for x in live):.0f}")


if __name__ == "__main__":
    main()
