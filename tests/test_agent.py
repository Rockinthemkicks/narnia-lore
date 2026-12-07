"""The channel agent's learning loop and scout, offline (a fake YouTube; no network, no keys)."""
from datetime import date, datetime, timezone

import pytest

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

from modules.agent import insights, scout
from modules.agent.youtube import NotConnected, YouTube


class FakeYT:
    def __init__(self):
        self.calls = []

    def uploads(self):
        return [{"id": "KkXJxPORlJI", "snippet": {"title": "The Dark History of Vice City Before GTA 6",
                                         "publishedAt": "2026-11-30T00:00:00Z", "channelId": "me"},
                 "contentDetails": {"duration": "PT9M32S"}, "statistics": {"viewCount": "1200"},
                 "status": {"privacyStatus": "public"}}]

    def report(self, start, end, metrics, dimensions=None, filters=None, **_):
        self.calls.append(metrics)
        if dimensions == "elapsedVideoTimeRatio":
            return [{"elapsedVideoTimeRatio": i / 100, "audienceWatchRatio": 1.0 - i / 100 * 0.6 - (0.2 if i > 40 else 0)}
                    for i in range(1, 101)]
        if dimensions == "insightTrafficSourceType":
            return [{"insightTrafficSourceType": "YT_SEARCH", "views": 700},
                    {"insightTrafficSourceType": "SUBSCRIBER", "views": 100}]
        if "Thumbnail" in metrics:
            raise RuntimeError("not available")
        return [{"views": 1150, "averageViewDuration": 200, "averageViewPercentage": 35.0, "likes": 40,
                 "subscribersGained": 12}]

    def search(self, q, after, **_):
        return [{"id": {"videoId": "x1"}}, {"id": {"videoId": "x2"}}, {"id": {"videoId": "x3"}}]

    def videos(self, ids):
        return [{"id": "x1", "snippet": {"title": "What happened to Tommy Vercetti", "channelId": "c1",
                                         "channelTitle": "Small", "publishedAt": "2026-11-20T00:00:00Z"},
                 "statistics": {"viewCount": "90000"}, "contentDetails": {"duration": "PT14M2S"}},
                {"id": "x2", "snippet": {"title": "Tommy Vercetti ending explained", "channelId": "c2",
                                         "channelTitle": "Big", "publishedAt": "2026-11-25T00:00:00Z"},
                 "statistics": {"viewCount": "50000"}, "contentDetails": {"duration": "PT11M"}},
                {"id": "x3", "snippet": {"title": "Tommy in 30 seconds #shorts", "channelId": "c1",
                                         "channelTitle": "Small", "publishedAt": "2026-11-25T00:00:00Z"},
                 "statistics": {"viewCount": "500000"}, "contentDetails": {"duration": "PT30S"}}]

    def channels(self, ids):
        return [{"id": "c1", "statistics": {"viewCount": "100000", "videoCount": "50", "subscriberCount": "3000"}},
                {"id": "c2", "statistics": {"viewCount": "90000000", "videoCount": "300", "subscriberCount": "900000"}}]


def test_not_connected_without_secrets(monkeypatch):
    for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
        monkeypatch.delenv(k, raising=False)
    with pytest.raises(NotConnected):
        YouTube()


def test_collect_learn_and_playbook_find_the_drop_off():
    data = insights.collect(FakeYT(), today=date(2026, 12, 5))
    v = data["videos"][0]
    assert v["averageViewPercentage"] == 35.0 and v["ctr_note"] and len(v["retention"]) == 100
    prods = insights.productions(os.path.join(ROOT, "reference", "episodes", "gaming"))
    res = insights.learn(data, prods)
    row = res["videos"][0]
    assert row["production"] == "vice-city-dark-history"            # matched by its recorded YouTube ID
    assert row["drop_offs"] and row["drop_offs"][0]["at"].startswith("3:")   # the cliff at ~41% of 9.5 min
    assert row["top_traffic"] == "YT_SEARCH"
    assert not res["enough_data"] and res["next_experiment"]
    md = insights.playbook_md(res, "scout")
    assert "Where viewers leave" in md and "Fewer than 5 videos" in md


def test_scout_ranks_outliers_by_channel_average():
    rows = scout.outliers(FakeYT(), now=datetime(2026, 12, 5, tzinfo=timezone.utc))
    assert rows[0]["channel"] == "Small" and rows[0]["outlier"] == 45.0      # 90k on a 2k-average channel
    assert rows[1]["outlier"] < 1 and len(rows) == 2          # the Short is left out
    assert "tommy" in scout.themes(rows) and "Small" in scout.scout_md(rows)


def test_budget_gate_fails_closed_and_rebuilds_episode_ledger(tmp_path, monkeypatch):
    import json
    from modules.agent import budget_gate
    monkeypatch.delenv("HO_ALLOW_EMPTY_LEDGER", raising=False)
    ep = tmp_path / "my-episode"
    ep.mkdir()
    g = tmp_path / "global.jsonl"
    ok, msg = budget_gate.check(str(ep), str(g))
    assert not ok and "Nothing was spent" in msg                      # no ledger: refuse
    now = datetime.now(timezone.utc).isoformat()
    g.write_text("\n".join(json.dumps(e) for e in [
        {"call_id": "a", "status": "pending", "time": now, "project": "my-episode", "estimate_usd": 4.0},
        {"call_id": "a", "status": "done", "time": now, "actual_usd": 4.0},
        {"call_id": "b", "status": "pending", "time": now, "project": "other", "estimate_usd": 1.0}]) + "\n")
    ok, msg = budget_gate.check(str(ep), str(g))
    assert ok and "This episode: $4.00" in msg and "This month: $5.00" in msg
    assert (ep / "costs.jsonl").exists()                              # rebuilt from the overall ledger
    monkeypatch.setattr(budget_gate, "limits", lambda: {"month": 5.0, "episode": 10.0, "run": 8.0})
    ok, msg = budget_gate.check(str(ep), str(g))
    assert not ok and "monthly limit" in msg


def test_upload_refuses_until_the_channel_has_a_name(tmp_path, monkeypatch):
    import json
    from modules.agent import upload
    ep = tmp_path / "ep"
    (ep / "publish").mkdir(parents=True)
    (ep / "production.json").write_text(json.dumps({"title": "T"}))
    (ep / "publish" / "description.txt").write_text("d")
    (tmp_path / "brand.json").write_text(json.dumps({"name": "CHANNEL NAME TBD"}))
    monkeypatch.setenv("UH_BRAND_FILE", str(tmp_path / "brand.json"))
    with pytest.raises(SystemExit, match="no name"):
        upload.upload(object(), str(ep), str(tmp_path / "v.mp4"))


def test_upload_is_private_disclosed_and_never_twice(tmp_path, monkeypatch):
    import json
    (tmp_path / "brand.json").write_text(json.dumps({"name": "Test Channel"}))
    monkeypatch.setenv("UH_BRAND_FILE", str(tmp_path / "brand.json"))
    from modules.agent import upload

    class R:
        def __init__(self, code, js=None, headers=None):
            self.status_code, self._js, self.headers, self.text = code, js or {}, headers or {}, ""

        def json(self):
            return self._js

    class Session:
        def __init__(self):
            self.sent = None

        def post(self, url, params=None, headers=None, data=None, timeout=None):
            if "thumbnails" in url:
                return R(403)
            self.sent = json.loads(data)
            return R(200, headers={"Location": "https://upload/session"})

        def put(self, url, headers=None, data=None, timeout=None):
            return R(200, {"id": "VID123"})

    class FakeYT:
        http = Session()

        def _auth(self):
            return {"Authorization": "Bearer x"}

    ep = tmp_path / "ep"
    (ep / "publish").mkdir(parents=True)
    (ep / "publish" / "description.txt").write_text("About this video ...")
    (ep / "production.json").write_text(json.dumps({"title": "A title"}))
    video = tmp_path / "v.mp4"
    video.write_bytes(b"0" * 10)
    thumb = tmp_path / "t.png"
    thumb.write_bytes(b"png")
    yt = FakeYT()
    res = upload.upload(yt, str(ep), str(video), str(thumb))
    assert res["youtube_id"] == "VID123" and res["privacy"] == "private" and res["thumbnail"].startswith("not set")
    st = yt.http.sent["status"]
    assert st["privacyStatus"] == "private" and st["containsSyntheticMedia"] is True
    assert json.load(open(ep / "production.json"))["youtube_id"] == "VID123"
    with pytest.raises(SystemExit):
        upload.upload(yt, str(ep), str(video))
    (ep / "production.json").write_text(json.dumps({"title": "A Title"}))
    yt.uploads = lambda: [{"id": "OLD", "snippet": {"title": "A title"}}]   # uploaded by hand earlier
    with pytest.raises(SystemExit, match="already has"):
        upload.upload(yt, str(ep), str(video))


# ---------- Narnia channel setup ----------

def test_narnia_franchise_continuities_and_protected_names():
    from modules.gaming.config import load_franchise
    from modules.prompt_lint import lint_prompt
    f = load_franchise("narnia")
    books = [g for g in f["games"] if g["continuity"] == "books"]
    assert len(books) == 7 and {"books", "walden-films", "netflix"} <= set(f["continuities"])
    errors, warnings = [], []
    lint_prompt(1, "Warm, wondrous, non-graphic. Aslan stands on a hill at dawn.", errors, warnings,
                style_conflicts=(), protected_terms=f["protected_terms"])
    assert any(e["rule"] == "protected_ip" for e in errors)
    errors, warnings = [], []
    lint_prompt(1, "Warm, wondrous, non-graphic. A great golden lion stands on a hill at dawn beside a beaver.",
                errors, warnings, style_conflicts=(), protected_terms=f["protected_terms"])
    assert not any(e["rule"] == "protected_ip" for e in errors)


def test_narnia_looks_have_scores_and_style_is_storybook():
    import json
    from modules.gaming import score
    from modules.gaming.config import load_mode
    looks = json.load(open(os.path.join(ROOT, "config", "looks.json")))["looks"]
    for name in ("new_creation", "charn", "winter", "wood_between_worlds", "golden_age", "southern_desert", "underland"):
        assert looks[name]["score"] in score.PRESETS, name
    mode = load_mode("gaming-lore")
    assert mode["style_file"] == "config/style_narnia.txt"
    assert "storybook" in open(os.path.join(ROOT, mode["style_file"])).read()


def test_agent_settings_point_at_narnia_and_keep_limits():
    import json
    cfg = json.load(open(os.path.join(ROOT, "config", "agent.json")))
    assert cfg["episodes_dir"] == "episodes/narnia"
    assert (cfg["monthly_cap_usd"], cfg["episode_cap_usd"], cfg["run_cap_usd"]) == (30, 10, 8)
    assert insights.episodes_dir().endswith(os.path.join("episodes", "narnia"))


def test_produce_workflow_commits_the_ledger_and_keeps_safeguards():
    text = open(os.path.join(ROOT, ".github", "workflows", "produce-episode.yml")).read()
    assert 'HO_SPEND_LEDGER: ${{ github.workspace }}/channel/spend_ledger.jsonl' in text
    assert "git add channel/spend_ledger.jsonl" in text and "actions/cache/save@v4\n        with:\n          path: |\n            ~/.historical_oddities" not in text
    assert 'if [ "$CONFIRM" != "RUN" ]' in text and "budget_gate" in text and "episodes/narnia/$SLUG" in text


def test_workflow_steps_have_no_empty_with_blocks():
    import glob
    import yaml
    for f in glob.glob(os.path.join(ROOT, ".github", "workflows", "*.yml")):
        for job in yaml.safe_load(open(f))["jobs"].values():
            for step in job["steps"]:
                assert not ("with" in step and step["with"] is None), (f, step)


def test_workflow_narrator_matches_the_brand_file():
    import json
    voice = json.load(open(os.path.join(ROOT, "config", "brand.json")))["narrator_voice_id"]
    text = open(os.path.join(ROOT, ".github", "workflows", "produce-episode.yml")).read()
    assert f"ELEVENLABS_VOICE_ID: ${{{{ secrets.ELEVENLABS_VOICE_ID || '{voice}' }}}}" in text
