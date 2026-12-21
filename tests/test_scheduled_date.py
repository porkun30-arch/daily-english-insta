"""定時実行の対象日の判定。実行：python -m unittest discover tests"""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from publish import scheduled_date  # noqa: E402

REEL = [1, 3, 5]  # 火木土


def utc(*a):
    return datetime(*a, tzinfo=timezone.utc)


class ScheduledDate(unittest.TestCase):
    def test_carousel(self):
        # 定刻どおり（12/22 06:40 JST）と、朝のうちの遅れ
        self.assertEqual(scheduled_date("06:40", utc(2026, 12, 21, 21, 40)), "2026-12-22")
        self.assertEqual(scheduled_date("06:40", utc(2026, 12, 21, 0, 39)), "2026-12-21")
        # 実際に起きた例：12/15 の実行が 12/16 00:39 JST に開始
        self.assertEqual(scheduled_date("06:40", utc(2026, 12, 15, 15, 39)), "2026-12-15")

    def test_reel(self):
        # 定刻どおり（12/22 火 20:40 JST）
        self.assertEqual(scheduled_date("20:40", utc(2026, 12, 22, 11, 40), REEL), "2026-12-22")
        # 実際に起きた例：12/19 → 翌 01:00、12/17 → 翌 02:19、12/15 → 翌 14:11（JST）
        self.assertEqual(scheduled_date("20:40", utc(2026, 12, 19, 16, 0), REEL), "2026-12-19")
        self.assertEqual(scheduled_date("20:40", utc(2026, 12, 17, 17, 19), REEL), "2026-12-17")
        self.assertEqual(scheduled_date("20:40", utc(2026, 12, 16, 5, 11), REEL), "2026-12-15")

    def test_year_boundary(self):
        # 12/31 木 のリールが元日 00:30 JST に開始
        self.assertEqual(scheduled_date("20:40", utc(2026, 12, 31, 15, 30), REEL), "2026-12-31")


if __name__ == "__main__":
    unittest.main()
