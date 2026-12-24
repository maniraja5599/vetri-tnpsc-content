"""python scripts/test_update_stats.py (no network, no credentials)"""

import datetime as dt
import unittest

import update_stats as u

NOW = dt.datetime(2026, 12, 23, 8, 0, tzinfo=dt.timezone.utc)


def ago(**k):
    return NOW - dt.timedelta(**k)


def user(uid, t):
    ms = str(int(t.timestamp() * 1000))
    return {"localId": uid, "createdAt": ms, "lastLoginAt": ms}


def backup(uid, t, version="1.0.7", quizzes=3):
    at = t.strftime("%Y-%m-%dT%H:%M:%S.123456789Z")
    return {"uid": uid, "at": at, "version": version, "quizzes": quizzes}


class Stats(unittest.TestCase):
    def setUp(self):
        users = [
            user("a", ago(hours=1)),
            user("b", ago(days=3)),
            user("c", ago(days=9)),
            user("d", ago(days=20)),
        ]
        backups = [
            backup("a", ago(minutes=5), "1.0.9"),
            backup("b", ago(days=1)),
            backup("c", ago(days=9)),
            {"uid": "d", "at": None, "version": "", "quizzes": 0},
        ]
        content = {"version": 40, "questions": [{"s": "ca", "d": "2026-12-21"}]}
        self.s = u.summarize(users, backups, content, NOW, {"total_questions": 2677})

    def test_counts(self):
        s = self.s
        self.assertEqual((s["signUps"], s["newToday"], s["new7d"], s["prev7d"]), (4, 1, 2, 1))
        self.assertEqual((s["activeToday"], s["backups"], s["backups7d"]), (1, 4, 2))
        self.assertEqual((s["oldUsers"], s["cameBack"]), (3, 1))
        self.assertEqual(s["quizzes"], 9)
        self.assertEqual(s["versions"], {"1.0.9": 1, "1.0.7": 1})
        self.assertEqual(s["totalQuestions"], 2677)

    def test_daily(self):
        d = self.s["daily"]
        self.assertEqual(len(d), 14)
        self.assertEqual(d[-1], {"d": "2026-12-23", "n": 1})
        self.assertEqual(sum(x["n"] for x in d), 3)

    def test_pages(self):
        play = (
            '"ratingValue":"4.705882549285889","ratingCount":"18"'
            '<div>100+</div><div class="x">Downloads</div>[[["1.0.7"]],'
        )
        self.assertEqual(
            u.parse_play(play),
            {"rating": 4.71, "ratingCount": 18, "installs": "100+", "playVersion": "1.0.7"},
        )
        self.assertEqual(u.parse_play("changed"), {})
        self.assertEqual(u.parse_telegram("<div>1 108 subscribers"), {"telegram": 1108})
        self.assertEqual(u.parse_telegram(""), {})

    def test_history_keeps_old_numbers(self):
        old = {
            "rating": 4.6,
            "telegram": 100,
            "history": [{"d": "2026-12-22", "signUps": 3}, {"d": "2026-12-23", "signUps": 3}],
        }
        s = u.add_history({"signUps": 4, "rating": 4.7}, old, NOW)
        self.assertEqual((s["rating"], s["telegram"]), (4.7, 100))
        self.assertEqual([h["d"] for h in s["history"]], ["2026-12-22", "2026-12-23"])
        self.assertEqual(s["history"][-1]["signUps"], 4)

    def test_firestore_round_trip(self):
        d = {"a": 1, "b": 4.7, "c": "x", "d": [{"n": 2}], "e": {"1.0.7": 3}, "f": []}
        self.assertEqual({k: u.from_value(u.to_value(v)) for k, v in d.items()}, d)


if __name__ == "__main__":
    unittest.main()
