"""Regression test (15 Dec 2026): Instagram answered media_publish with a 500 error but the post
went live (ig-14). The robot logged FAILED and never wrote posted.json, so the slot could have
gone out again. Run: python3 scripts/ig-post/tests/test_publish_error.py  (exit 0 = pass)."""
import io, json, os, runpy, sys, tempfile, shutil, urllib.error, urllib.request, base64

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
CAP = "A test caption for the robot."
work = tempfile.mkdtemp()
shutil.copy(os.path.join(SRC, "post.py"), work)
json.dump({"tz": "Australia/Melbourne", "slots": [["t/ig-99", "2026-12-15 17:00"]]}, open(os.path.join(work, "slots.json"), "w"))
json.dump({}, open(os.path.join(work, "posted.json"), "w"))
os.makedirs(os.path.join(work, "override", "t", "ig-99"))
open(os.path.join(work, "override", "t", "ig-99", "caption.txt"), "w").write(CAP)

live, puts = [], []


class R(io.BytesIO):
    def __enter__(self): return self
    def __exit__(self, *a): pass


def fake(req, timeout=None):
    url = req.full_url if hasattr(req, "full_url") else req
    meth = req.get_method() if hasattr(req, "get_method") else "GET"
    if "api.github.com" in url and "/contents/t/ig-99" in url:
        return R(json.dumps([{"name": "01.jpg"}]).encode())
    if "posted.json" in url:
        if meth == "PUT":
            puts.append(json.loads(base64.b64decode(json.loads(req.data)["content"])))
            return R(b"{}")
        return R(json.dumps({"sha": "x", "content": base64.b64encode(b"{}").decode()}).encode())
    if "/media_publish" in url:
        live.append({"caption": CAP, "permalink": "https://www.instagram.com/p/TEST/", "timestamp": "2026-12-15T06:03:27+0000"})
        raise urllib.error.HTTPError(url, 500, "err", {}, io.BytesIO(b'{"error":{"code":2}}'))
    if url.split("?")[0].endswith("/media") and meth == "GET":
        return R(json.dumps({"data": live}).encode())
    if url.split("?")[0].endswith("/media"):
        return R(b'{"id": "c1"}')
    if "status_code" in url:
        return R(b'{"status_code": "FINISHED"}')
    raise AssertionError("unexpected call " + url)


urllib.request.urlopen = fake
os.environ.update(IG_ACCESS_TOKEN="EAtest", ONLY="t/ig-99", GITHUB_TOKEN="x")
os.environ.pop("DRY_RUN", None)
import time
time.sleep = lambda s: None
try:
    runpy.run_path(os.path.join(work, "post.py"), run_name="__main__")
except SystemExit:
    pass
ok = any(p.get("t/ig-99") == "https://www.instagram.com/p/TEST/" for p in puts)
print("PASS" if ok else "FAIL: post went live but posted.json was not written")
sys.exit(0 if ok else 1)
