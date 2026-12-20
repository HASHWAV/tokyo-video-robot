"""Tokyo Video Robot.

Each night: takes the next videos from videos.json, has Gemini watch each one
twice (pass 1 = full brief, pass 2 = check the brief against the video and fix
it), and saves the result to briefs/. Progress is kept in state.json.
Only needs the GEMINI_API_KEY secret. Uses the free tier (8 h of YouTube/day).
"""
import json, os, sys, time, datetime, subprocess, urllib.request, urllib.error

KEY = os.environ.get("GEMINI_API_KEY", "").strip()
NIGHT_BUDGET_MIN = float(os.environ.get("NIGHT_BUDGET_MIN", "460"))  # video minutes incl. both passes
MAX_VIDEOS = int(os.environ.get("MAX_VIDEOS", "60"))
MODELS = [m for m in os.environ.get("MODELS", "gemini-3.8-flash,gemini-3.7-flash,gemini-3-flash-preview,gemini-3.5-flash-lite").split(",") if m]
URL = "https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"

PASS1 = open("prompt.md", encoding="utf-8").read()
PASS2 = """You are checking a brief that another AI wrote about this video. Watch the WHOLE video again, \
carefully, including every chart on screen, and compare it with the brief below.

1. List everything the brief MISSED (rules she says, trades, prices, chart drawings, new concepts), with timestamps.
2. List anything the brief got WRONG (wrong price, wrong direction, wrong rule, something she never said), with timestamps and the correct version.
3. Then write the CORRECTED BRIEF in full, using the same 6 sections, with every fix included. \
If a number isn't visible, write "not shown" - never guess.

Start your answer with the heading "## Check" for parts 1-2 and "## Corrected brief" for part 3.

THE BRIEF TO CHECK:
"""


def ask(video_id, text):
    body = {"contents": [{"parts": [
        {"fileData": {"fileUri": f"https://www.youtube.com/watch?v={video_id}", "mimeType": "video/*"}},
        {"text": text}]}],
        "generationConfig": {"temperature": 0.2, "maxOutputTokens": 16384}}
    errors = []
    for model in MODELS:
        for attempt in range(3):
            req = urllib.request.Request(URL.format(m=model), data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
            try:
                with urllib.request.urlopen(req, timeout=900) as r:
                    data = json.load(r)
                parts = data["candidates"][0]["content"]["parts"]
                out = "".join(p.get("text", "") for p in parts).strip()
                if out:
                    return out, model
                errors.append(f"{model}: empty answer")
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="ignore")[:400]
                errors.append(f"{model}: HTTP {e.code}: {msg[:200]}")
                if e.code == 404:
                    break  # model name not available, try next model
                low = msg.lower().replace(" ", "")
                if e.code == 429 and ("perday" in low or "daily" in low or "8hours" in low):
                    raise SystemExit("Daily free limit reached - stopping until tomorrow. " + msg)
                time.sleep(30 * (attempt + 1))
            except Exception as e:  # network hiccup
                errors.append(f"{model}: {e!r}"[:200])
                time.sleep(20)
    raise RuntimeError(" | ".join(errors[-6:]))


def save(msg):
    """Commit and push after every video so nothing is lost if the run stops."""
    if not os.environ.get("GITHUB_ACTIONS"):
        return
    run = lambda *a: subprocess.run(list(a), capture_output=True, text=True)
    run("git", "add", "-A", "briefs", "state.json")
    if run("git", "diff", "--cached", "--quiet").returncode == 0:
        return
    run("git", "commit", "-m", msg)
    run("git", "pull", "--rebase", "-q")
    r = run("git", "push", "-q")
    print("  saved" if r.returncode == 0 else "  save failed: " + r.stderr[:200], flush=True)


def main():
    if not KEY:
        sys.exit("Missing GEMINI_API_KEY secret.")
    videos = json.load(open("videos.json"))
    state = json.load(open("state.json")) if os.path.exists("state.json") else {"done": {}, "failed": {}}
    os.makedirs("briefs", exist_ok=True)
    used, count, fails_in_row = 0.0, 0, 0
    have = {f.split("-", 1)[1][:-3] for f in os.listdir("briefs") if f.endswith(".md")}
    for v in videos:
        if v["id"] in state["done"] or v["id"] in have:
            continue
        cost = v["minutes"] * 2
        if count and (used + cost > NIGHT_BUDGET_MIN or count >= MAX_VIDEOS):
            break
        print(f"#{v['order']} {v['title']} ({v['minutes']} min)", flush=True)
        try:
            brief, m1 = ask(v["id"], PASS1)
            checked, m2 = ask(v["id"], PASS2 + brief)
        except RuntimeError as e:
            print("  failed:", e, flush=True)
            state["failed"][v["id"]] = str(e)[:300]
            json.dump(state, open("state.json", "w"), indent=1)
            fails_in_row += 1
            if fails_in_row >= 2:
                print("Two failures in a row - probably today's free limit. Stopping.")
                break
            continue
        name = f"briefs/{v['order']:03d}-{v['id']}.md"
        url = f"https://www.youtube.com/watch?v={v['id']}"
        with open(name, "w", encoding="utf-8") as f:
            f.write(f"# {v['title']}\n\n{url}  \nGroup: {v['group']} | Length: {v['minutes']} min | "
                    f"Models: {m1} / {m2} | Analyzed: {datetime.date.today()}\n\n"
                    f"{checked}\n\n---\n\n<details><summary>First-pass brief</summary>\n\n{brief}\n\n</details>\n")
        state["done"][v["id"]] = {"file": name, "date": str(datetime.date.today())}
        state["failed"].pop(v["id"], None)
        used += cost
        count += 1
        fails_in_row = 0
        json.dump(state, open("state.json", "w"), indent=1)
        save(f"Brief #{v['order']} {v['id']}")
    json.dump(state, open("state.json", "w"), indent=1)
    left = sum(1 for v in videos if v["id"] not in state["done"])
    print(f"Tonight: {count} videos, ~{used:.0f} video-minutes. Left: {left}.")


if __name__ == "__main__":
    main()
