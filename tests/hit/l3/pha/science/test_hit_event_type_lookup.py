import unittest
from pathlib import Path

from imap_l3_processing.hit.l3.pha.science.cosine_correction_lookup_table import (
    DetectedRange,
    DetectorRange,
    DetectorSide,
)
from imap_l3_processing.hit.l3.pha.science.hit_event_type_lookup import (
    HitEventTypeLookup,
    Rule,
)
from tests.test_helpers import with_tempdir


class TestHitEventTypeLookup(unittest.TestCase):
    @with_tempdir
    def test_hit_event_type_lookup_from_csv(self, tmp_dir: Path):
        fake_lookup_path = tmp_dir / "test_lookup.csv"
        with open(fake_lookup_path, "w") as csvfile:
            csvfile.write(
                "\n".join(  # noqa: FLY002
                    [
                        "L1A4,L1B14,L2A,L3A,L2B,L40B,L4B14,Range",
                        "1,0,1,0,0,0,0,2A",
                        "1,0,1,1,0,*,0,3A",
                        "1,0,1,1,1,*,0,3A",
                        "0,1,0,*,1,*,1,2B",
                        "*,0,0,1,1,*,0,NOCALC",
                    ]
                )
            )

        lookup = HitEventTypeLookup.from_csv(fake_lookup_path)
        self.assertEqual(4, len(lookup._rules))

        Range2A = DetectedRange(DetectorRange.R2, DetectorSide.A)
        Range3A = DetectedRange(DetectorRange.R3, DetectorSide.A)
        Range2B = DetectedRange(DetectorRange.R2, DetectorSide.B)

        test_cases = [
            (
                Rule(Range2A, ["L1A4", "L2A"], ["L1B14", "L3A", "L2B", "L40B", "L4B14"]),
                {"L1A4", "L2A"},
            ),
            (
                Rule(Range3A, ["L1A4", "L2A", "L3A"], ["L1B14", "L2B", "L4B14"]),
                {"L1A4", "L2A", "L3A"},
            ),
            (
                Rule(Range3A, ["L1A4", "L2A", "L3A", "L2B"], ["L1B14", "L4B14"]),
                {"L1A4", "L2A", "L3A", "L2B", "L40B"},
            ),
            (
                Rule(Range2B, ["L1B14", "L2B", "L4B14"], ["L1A4", "L2A"]),
                {"L1B14", "L2B", "L4B14"},
            ),
            (None, {"L3A", "L2B", "L40B"}),
        ]
        for expected, detector_groups in test_cases:
            with self.subTest(detector_groups):
                self.assertEqual(expected, lookup.lookup_range(detector_groups))
