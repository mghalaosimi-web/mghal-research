import importlib.util
import unittest
from pathlib import Path

import geopandas as gpd
from shapely.geometry import LineString, MultiLineString

SCRIPT = Path(__file__).resolve().parents[1] / "validate_codab_yem.py"
SPEC = importlib.util.spec_from_file_location("validate_codab_yem", SCRIPT)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


def frame(rows):
    return gpd.GeoDataFrame(
        rows,
        geometry="geometry",
        crs="EPSG:4326",
    )


class AdminlinesOrderIndependentParityTests(unittest.TestCase):
    def setUp(self):
        self.left = frame([
            {"a_pcode": "YE01", "b_pcode": "YE02", "line_code": "L1", "level": 1,
             "a_name": "Alpha", "geometry": LineString([(44.0, 15.0), (44.1, 15.1)])},
            {"a_pcode": "YE02", "b_pcode": "YE03", "line_code": "L2", "level": 2,
             "a_name": "Beta", "geometry": LineString([(44.1, 15.1), (44.2, 15.2)])},
            {"a_pcode": "YE03", "b_pcode": "YE04", "line_code": "L3", "level": 3,
             "a_name": "Gamma", "geometry": LineString([(44.2, 15.2), (44.3, 15.3)])},
        ])

    def test_shuffled_rows_and_reversed_line_direction_match(self):
        right = self.left.iloc[[2, 0, 1]].copy().reset_index(drop=True)
        right.at[1, "geometry"] = MultiLineString([[(44.1, 15.1), (44.0, 15.0)]])
        self.assertTrue(VALIDATOR.attrs_parity(self.left, right, "yem_adminlines")["multiset_equal"])
        self.assertTrue(VALIDATOR.geom_parity(self.left, right, "yem_adminlines")["multiset_equal"])
        composite = VALIDATOR.line_record_parity(self.left, right)
        self.assertTrue(composite["multiset_equal"])
        self.assertTrue(composite["record_identity_proven"])

    def test_attribute_mutation_is_detected(self):
        right = self.left.iloc[[2, 0, 1]].copy().reset_index(drop=True)
        right.at[0, "a_name"] = "Changed"
        result = VALIDATOR.line_record_parity(self.left, right)
        self.assertFalse(result["multiset_equal"])
        self.assertGreater(result["left_only_record_count"], 0)
        self.assertGreater(result["right_only_record_count"], 0)

    def test_five_centimeter_geometry_change_is_not_matched(self):
        right = self.left.copy()
        right.at[0, "geometry"] = LineString([(44.0, 15.0), (44.1000005, 15.1)])
        result = VALIDATOR.line_record_parity(self.left, right)
        self.assertFalse(result["multiset_equal"])
        self.assertEqual(result["hausdorff_candidate_tolerance_m"], 0.01)

    def test_geometry_mutation_is_detected(self):
        right = self.left.iloc[[2, 0, 1]].copy().reset_index(drop=True)
        right.at[0, "geometry"] = LineString([(44.2, 15.2), (44.31, 15.3)])
        result = VALIDATOR.line_record_parity(self.left, right)
        self.assertFalse(result["multiset_equal"])

    def test_identical_duplicate_records_are_reported_as_ambiguous(self):
        duplicate = self.left.iloc[[0, 0]].copy().reset_index(drop=True)
        result = VALIDATOR.line_record_parity(duplicate, duplicate.iloc[::-1].reset_index(drop=True))
        self.assertTrue(result["multiset_equal"])
        self.assertFalse(result["record_identity_proven"])
        self.assertEqual(result["duplicate_signature_groups_left"], 1)
        self.assertEqual(result["duplicate_records_left"], 1)
        self.assertEqual(len(result["duplicate_signature_details_left"]), 1)
        self.assertEqual(len(result["duplicate_signature_details_left"][0]["rows"]), 2)

    def test_row_order_is_not_reported_as_matching_basis(self):
        result = VALIDATOR.line_record_parity(self.left, self.left.iloc[::-1].reset_index(drop=True))
        self.assertNotIn("row_order", result["match_basis"])
        self.assertIn("metric_geometry", result["match_basis"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
