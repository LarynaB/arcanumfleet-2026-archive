"""Unit tests for ArcanumFleet 2026 Archive Solana Memo attestation."""

import unittest

from archive_digest import build_solana_memo_attestation


class TestArchiveDigest(unittest.TestCase):
    def test_memo_attestation_is_deterministic_and_under_566_bytes(self) -> None:
        m = [{"date": "2026-12-30", "title": "Arcanum VerifyNet (NetUID 827)"}]
        a = build_solana_memo_attestation("LarynaB", 2026, m)
        b = build_solana_memo_attestation("LarynaB", 2026, m)
        self.assertEqual(a["sha256"], b["sha256"])
        self.assertTrue(a["within_limit"])
        self.assertLessEqual(a["memo_bytes"], 566)
        self.assertTrue(a["memo_utf8"].startswith("arcanumfleet:2026-archive:"))


if __name__ == "__main__":
    unittest.main()
