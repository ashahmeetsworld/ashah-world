"""Instagram posting robot v2.5 (GitHub Actions, no Claude needed). 29 Nov 2026.
v2.5 (15 Dec 2026): if Instagram answers the publish with an error, the robot looks for the post and,
if it is live, still writes it to posted.json (ig-14 went live after a 500 and was never recorded).
v2.4 (8 Dec 2026, Ashah's rule): once a slot is posted it is NEVER posted again, whatever Instagram
shows. Removing or archiving a post is his call. posted.json is the only record: the robot writes each
slot into it the moment it publishes, and nothing ever clears it. A post missing from Instagram never
starts a catch-up. (v2.3 only checked Instagram, so ig-04 went up again on 8 Dec after he archived it.)
v2.1: a slot can name its own media branch (third item in slots.json), a folder holding reel.mp4 +
cover.jpg posts as a reel.
v2.2 (1 Dec 2026): no comments, ever, and a caption holding a web link is not posted. On Instagram
every CTA points to the link in bio.
v2.3 (1 Dec 2026): a file in scripts/ig-post/override/<folder>/ (caption.txt or a slide) wins over the
media branch copy, so a fixed caption or slide goes out without touching the media branch.
GitHub's own timer started this robot only every 6 to 10 hours (reel4 was missed on 27 Nov), so
the robot now keeps its own clock: each run posts anything due (catching up slots up to 7 days
late), then stays awake and posts the next slot on the minute if it is within the next ~5.5 hours,
then starts the next run itself. The GitHub timer stays on only to restart the chain if it breaks.
Never double-posts: a slot is skipped if posted.json has it (the only record that counts), Instagram already has its caption, or
any post went up between this slot's time and the next slot's time. Checked again right before
publishing. Env: IG_ACCESS_TOKEN (repo secret). DRY_RUN=1 builds containers but never publishes."""
import os, re, sys, json, time, datetime as dt, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
T = os.environ["IG_ACCESS_TOKEN"]
DRY = bool(os.environ.get("DRY_RUN"))
ONLY = os.environ.get("ONLY", "").strip()  # manual run: post this one folder now
B = "https://graph.instagram.com/v26.0" if T.startswith("IG") else "https://graph.facebook.com/v26.0"
BRANCH = "nov-orbit-swap"  # default media branch; a slot can name another one
RAW0 = "https://raw.githubusercontent.com/ashahmeetsworld/ashah-world/"
FOLDER_BRANCH = {}  # filled from slots.json


def br(f):
    return FOLDER_BRANCH.get(f, BRANCH)


def raw(f):
    return RAW0 + br(f) + "/"


OV = os.path.join(HERE, "override")  # v2.3: fixed copies on main win over the media branch


def mu(f, x):
    """Public address of one media file: the override on main if there is one, else the media branch."""
    if os.path.exists(os.path.join(OV, f, x)):
        return RAW0 + "main/scripts/ig-post/override/" + f + "/" + x
    return raw(f) + f + "/" + x
GH = "https://api.github.com/repos/ashahmeetsworld/ashah-world/contents/"
U = "17841443383606084"  # @ashah.world


def api(m, p, **kw):
    kw["access_token"] = T
    d = urllib.parse.urlencode(kw)
    req = urllib.request.Request(f"{B}/{p}" + ("?" + d if m == "GET" else ""),
                                 data=None if m == "GET" else d.encode(), method=m)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print("ERR", e.read().decode()[:500].replace(T, "***"))
        raise


def get(url, auth=False):
    req = urllib.request.Request(url)
    if auth and os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode()


def key(s):
    return " ".join(s.split())[:80]


def caption(f):
    o = os.path.join(OV, f, "caption.txt")
    if os.path.exists(o):
        return open(o).read().strip()
    if f.startswith("reel"):
        return get(raw(f) + f"reels/reel{f[4:]}-caption.txt").strip()
    return get(raw(f) + f + "/caption.txt").strip()


def wait(i):
    for _ in range(120):
        s = api("GET", i, fields="status_code").get("status_code")
        if s in ("FINISHED", None):
            return
        if s == "ERROR":
            raise SystemExit("container error " + i)
        time.sleep(5)
    raise SystemExit("timeout " + i)


def publish(f, cap, when):
    RAW = raw(f)
    names = [] if f.startswith("reel") else sorted(
        x["name"] for x in json.loads(get(GH + f + "?ref=" + br(f), auth=True)))
    if f.startswith("reel"):
        n = f[4:]
        c = api("POST", f"{U}/media", media_type="REELS", video_url=RAW + f"reels/reel{n}.mp4",
                cover_url=RAW + f"reels/reel{n}-cover.jpg", caption=cap, share_to_feed="true")["id"]
        wait(c)
    elif "reel.mp4" in names:
        c = api("POST", f"{U}/media", media_type="REELS", video_url=RAW + f + "/reel.mp4",
                cover_url=RAW + f + "/cover.jpg", caption=cap, share_to_feed="true")["id"]
        wait(c)
    else:
        media = [x for x in names if x[:2].isdigit() and x.endswith((".mp4", ".jpg"))]
        try:
            tags = json.loads(get(RAW + f + "/tags.json")) if "tags.json" in names else {}
        except Exception:
            tags = {}
        kids = []
        for x in media:
            if x.endswith(".mp4"):
                r = api("POST", f"{U}/media", media_type="VIDEO", video_url=mu(f, x), is_carousel_item="true")
            elif x in tags:
                ut = json.dumps([{"username": u, "x": 0.5, "y": 0.55} for u in tags[x]])
                try:
                    r = api("POST", f"{U}/media", image_url=mu(f, x), is_carousel_item="true", user_tags=ut)
                except Exception:
                    print("tag failed, posting", x, "without tag")
                    r = api("POST", f"{U}/media", image_url=mu(f, x), is_carousel_item="true")
            else:
                r = api("POST", f"{U}/media", image_url=mu(f, x), is_carousel_item="true")
            kids.append(r["id"])
            print(" ", x, r["id"])
        for k in kids:
            wait(k)
        c = api("POST", f"{U}/media", media_type="CAROUSEL", children=",".join(kids), caption=cap)["id"]
        wait(c)
    if DRY:
        return "dry run OK (container built, not published)"
    link = slot_done(f, when, recent_posts(), cap)  # last check right before going live
    if link and not ONLY:
        return f"skipped, a post went live while this was being built {link}"
    try:
        p = api("POST", f"{U}/media_publish", creation_id=c)["id"]
        url = api("GET", p, fields="permalink")["permalink"]
    except Exception:
        # v2.5 (15 Dec 2026): Instagram can answer with an error yet still publish (ig-14).
        # Look for the post before calling it a failure, so posted.json is never skipped.
        url = None
        for _ in range(6):
            time.sleep(20)
            url = find_live(cap)
            if url:
                break
        if not url:
            raise
    record(f, url)  # v2.4: written straight away, so this slot can never go out again
    out = "published " + url
    # v2.2: the robot never posts comments. On Instagram every CTA points to the link in bio
    # (Ashah, 1 Dec 2026). A comment.txt in a folder is ignored.
    return out


S = json.load(open(os.path.join(HERE, "slots.json")))
tz = ZoneInfo(S["tz"])
GRACE = dt.timedelta(minutes=2)          # post this long after the slot time (lets a Claude run go first)
CATCH_UP = dt.timedelta(days=7)          # a missed slot still goes out up to 7 days late
AWAKE = dt.timedelta(hours=5, minutes=30)  # how long one run stays awake waiting for the next slot
EARLY = dt.timedelta(minutes=15)
posted = json.load(open(os.path.join(HERE, "posted.json")))
SLOTS = sorted((dt.datetime.strptime(s[1], "%Y-%m-%d %H:%M").replace(tzinfo=tz), s[0]) for s in S["slots"])
FOLDER_BRANCH.update({s[0]: s[2] for s in S["slots"] if len(s) > 2})


def slot_done(f, when, recent, cap=None):
    """Link of the post that already covers this slot, or None."""
    if f in posted:
        return posted[f]
    if cap is not None:
        for m in recent:
            if key(m.get("caption") or "") == key(cap):
                return m.get("permalink")
    later = [w for w, _ in SLOTS if w > when]
    end = (later[0] - EARLY) if later else None
    others = {key(c) for g, c in all_captions().items() if g != f and c}
    for m in recent:
        if key(m.get("caption") or "") in others:
            continue  # that post is another slot's (for example a late catch-up), not this one
        ts = dt.datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        if ts >= when - EARLY and (end is None or ts < end):
            return m.get("permalink")
    return None


_caps = {}


def all_captions():
    for _, g in SLOTS:
        if g not in _caps:
            try:
                _caps[g] = caption(g)
            except Exception:
                _caps[g] = ""
    return _caps


def find_live(cap):
    """Permalink of a live post with this caption, or None."""
    for m in recent_posts():
        if key(m.get("caption") or "") == key(cap):
            return m.get("permalink")
    return None


def recent_posts():
    return api("GET", f"{U}/media", fields="caption,permalink,timestamp", limit=40).get("data", [])


def handle(f, when):
    """Post one slot unless it is already covered. Returns True if it failed."""
    t = f"{when:%Y-%m-%d %H:%M}"
    link = slot_done(f, when, recent_posts())
    if link and not ONLY:
        print(f"{f} ({t}): already live {link}")
        return False
    cap = caption(f)
    if "orbit" in cap.lower():
        # Orbit is off every touchpoint (6 Nov 2026): never post a caption that still mentions it
        print(f"{f} ({t}): HELD, caption on {br(f)} still mentions Orbit")
        return True
    if re.search(r"https?://|www\.|\.(io|com|world|au)/", cap, re.I):
        # Instagram links live in the bio only (1 Dec 2026): never post a caption holding a web link
        print(f"{f} ({t}): HELD, caption on {br(f)} holds a web link; point it to the link in bio")
        return True
    link = slot_done(f, when, recent_posts(), cap)
    if link:
        if f not in posted and find_live(cap):
            record(f, link)  # v2.5: live but never recorded (an earlier run hit an error): record it now
        print(f"{f} ({t}): already live {link}")
        return False
    try:
        print(f"{f} ({t}): {publish(f, cap, when)}", flush=True)
        return False
    except BaseException as e:
        print(f"{f} ({t}): FAILED {e}")
        return True


def record(f, url):
    """v2.4: add this slot to posted.json on main for good. Never removes anything."""
    posted[f] = url
    api_gh = GH + "scripts/ig-post/posted.json"
    hdr = {"Authorization": "Bearer " + os.environ.get("GITHUB_TOKEN", ""), "Accept": "application/vnd.github+json"}
    for n in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(api_gh + "?ref=main", headers=hdr), timeout=60) as r:
                cur = json.load(r)
            import base64
            live = json.loads(base64.b64decode(cur["content"]).decode())
            live.setdefault(f, url)
            body = json.dumps({"message": f"IG robot: {f} posted, never post again [skip ci]", "branch": "main",
                               "sha": cur["sha"], "content": base64.b64encode(
                                   (json.dumps(live, indent=1) + "\n").encode()).decode()}).encode()
            urllib.request.urlopen(urllib.request.Request(api_gh, data=body, method="PUT", headers=hdr), timeout=60).read()
            print(f"{f}: saved to posted.json")
            return
        except Exception as e:
            print(f"{f}: posted.json save try {n + 1} failed: {e}")
            time.sleep(10)
    # Could not save: stop the whole chain loudly rather than risk this slot ever going out again.
    print(f"STOP: {f} is live at {url} but posted.json could not be saved. Add it by hand, then restart the robot.")
    os._exit(1)


def relay():
    """Start the next robot run (workflow_dispatch is allowed with the job's own GITHUB_TOKEN)."""
    req = urllib.request.Request(
        "https://api.github.com/repos/ashahmeetsworld/ashah-world/actions/workflows/ig-post.yml/dispatches",
        data=json.dumps({"ref": "main"}).encode(), method="POST",
        headers={"Authorization": "Bearer " + os.environ.get("GITHUB_TOKEN", ""),
                 "Accept": "application/vnd.github+json"})
    try:
        urllib.request.urlopen(req, timeout=60).read()
        print("next run started")
    except Exception as e:
        print("could not start the next run (the GitHub timer will):", e)


def due_now(now):
    if ONLY:
        return [(w, f) for w, f in SLOTS if f == ONLY]
    return [(w, f) for w, f in SLOTS if w + GRACE <= now <= w + CATCH_UP and f not in posted]


failed = False
started = dt.datetime.now(tz)
print(f"{started:%a %d %b %H:%M} Melbourne: robot v2.5 awake")
for w, f in due_now(started):
    failed |= handle(f, w)
if not ONLY:
    # Stay awake for any slot coming up before this run ends, and post it on the minute.
    for w, f in SLOTS:
        now = dt.datetime.now(tz)
        if now < w + GRACE <= started + AWAKE and f not in posted:
            print(f"{now:%a %d %b %H:%M} Melbourne: waiting for {f} ({w:%a %d %b %H:%M})", flush=True)
            time.sleep(max(0, (w + GRACE - now).total_seconds()))
            failed |= handle(f, w)
    nxt = [(w, f) for w, f in SLOTS if w > dt.datetime.now(tz) and f not in posted]
    print(f"{dt.datetime.now(tz):%a %d %b %H:%M} Melbourne: next slot "
          + (f"{nxt[0][1]} ({nxt[0][0]:%a %d %b %H:%M})" if nxt else "none scheduled"), flush=True)
    if nxt and not DRY:
        # Keep the chain going: rest out the rest of this run, then start the next run ourselves.
        rest = (started + AWAKE - dt.datetime.now(tz)).total_seconds()
        if rest > 0:
            time.sleep(rest)
        relay()
sys.exit(1 if failed else 0)
