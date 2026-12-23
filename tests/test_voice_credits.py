"""ElevenLabs credits pre-flight, offline (a fake API)."""
import requests

from modules.agent import voice_credits as vc


class R:
    def __init__(self, data=None, code=200):
        self.data, self.status_code = data, code

    def json(self):
        return self.data


def plan(used, limit=10000, **kw):
    return lambda *a, **k: R({"character_count": used, "character_limit": limit, **kw})


def test_enough_and_short():
    assert vc.check(8000, "k", plan(0))[0]
    ok, msg = vc.check(8000, "k", plan(9995))  # Dec 10: 5 credits left
    assert not ok and "Nothing was spent" in msg


def test_cached_episode_needs_nothing():
    assert vc.check(0, "k", plan(10000))[0]


def test_overage_allowed_or_not():
    assert vc.check(8000, "k", plan(9995, max_credit_limit_extension="unlimited"))[0]
    assert vc.check(8000, "k", plan(9995, max_credit_limit_extension=20000))[0]
    assert not vc.check(8000, "k", plan(9995, max_credit_limit_extension=0, can_extend_character_limit=True))[0]


def test_unreadable_balance_warns_but_continues():
    def down(*a, **k):
        raise requests.ConnectionError("x")
    for get in (lambda *a, **k: R(code=401), down, lambda *a, **k: R({})):
        ok, msg = vc.check(8000, "secret-key", get)
        assert ok and "::warning::" in msg and "secret-key" not in msg
