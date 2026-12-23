import importlib.util
import unittest
from pathlib import Path

import geopandas as gpd
from shapely.geometry import LineString, MultiLineString, Polygon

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
        self.assertTrue(composite["unique_composite_correspondence_proven"])

    def test_attribute_mutation_is_detected(self):
        right = self.left.iloc[[2, 0, 1]].copy().reset_index(drop=True)
        right.at[0, "a_name"] = "Changed"
        result = VALIDATOR.line_record_parity(self.left, right)
        self.assertFalse(result["multiset_equal"])
        self.assertGreater(result["unmatched_left_record_count"], 0)
        self.assertGreater(result["unmatched_right_record_count"], 0)

    def test_five_centimeter_geometry_change_is_not_matched(self):
        right = self.left.copy()
        right.at[0, "geometry"] = LineString([(44.0, 15.0), (44.1000005, 15.1)])
        result = VALIDATOR.line_record_parity(self.left, right)
        self.assertFalse(result["multiset_equal"])
        self.assertEqual(result["hausdorff_candidate_tolerance_m"], 0.0005)

    def test_geometry_mutation_is_detected(self):
        right = self.left.iloc[[2, 0, 1]].copy().reset_index(drop=True)
        right.at[0, "geometry"] = LineString([(44.2, 15.2), (44.31, 15.3)])
        result = VALIDATOR.line_record_parity(self.left, right)
        self.assertFalse(result["multiset_equal"])

    def test_identical_duplicate_records_are_reported_as_ambiguous(self):
        duplicate = self.left.iloc[[0, 0]].copy().reset_index(drop=True)
        result = VALIDATOR.line_record_parity(duplicate, duplicate.iloc[::-1].reset_index(drop=True))
        self.assertTrue(result["multiset_equal"])
        self.assertFalse(result["unique_composite_correspondence_proven"])
        self.assertEqual(result["ambiguous_attribute_group_count"], 1)
        self.assertEqual(result["ambiguous_record_count"], 4)
        self.assertTrue(result["multiset_equal"])
        self.assertFalse(result["unique_composite_correspondence_proven"])

    def test_row_order_is_not_reported_as_matching_basis(self):
        result = VALIDATOR.line_record_parity(self.left, self.left.iloc[::-1].reset_index(drop=True))
        self.assertNotIn("row_order", result["match_basis"])
        self.assertIn("hausdorff", result["match_basis"])

    def test_empty_layers_are_handled_without_false_matches(self):
        empty = frame([{"a_pcode": None, "b_pcode": None, "line_code": None, "level": None,
                        "a_name": None, "geometry": None}]).iloc[0:0].copy()
        result = VALIDATOR.line_record_parity(empty, empty.copy())
        self.assertTrue(result["multiset_equal"])
        self.assertTrue(result["unique_composite_correspondence_proven"])
        mismatch = VALIDATOR.line_record_parity(self.left, empty)
        self.assertFalse(mismatch["multiset_equal"])
        self.assertEqual(mismatch["unmatched_left_record_count"], 3)

    def test_null_geometry_is_unmatched_and_does_not_crash_other_records(self):
        right = self.left.iloc[[2, 0, 1]].copy().reset_index(drop=True)
        right.at[1, "geometry"] = None
        result = VALIDATOR.line_record_parity(self.left, right)
        self.assertFalse(result["multiset_equal"])
        self.assertEqual(result["unique_matched_records"], 2)
        self.assertEqual(result["unmatched_right_record_count"], 1)

    def test_invalid_geometry_is_detected_and_reported(self):
        invalid = gpd.GeoDataFrame(
            {"geometry": [Polygon([(0, 0), (1, 1), (1, 0), (0, 1), (0, 0)])]},
            geometry="geometry",
            crs="EPSG:4326",
        )
        result = VALIDATOR.inspect_geometries(invalid)
        self.assertEqual(result["invalid_geometries"], 1)
        self.assertIn("Self-intersection", result["invalid_details"][0]["reason"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
