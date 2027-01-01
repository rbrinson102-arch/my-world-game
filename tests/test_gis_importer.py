"""Offline unit tests for the Goldsboro ArcGIS importer."""
import unittest
from unittest.mock import patch

from tools.gis import import_arcgis


ROAD_CONFIG = {
    "url": "https://example.test/roads/0",
    "geometry": "esriGeometryPolyline",
    "objectIdField": "OBJECTID_12",
    "fields": "OBJECTID_12,STNAME",
    "description": "test roads",
}


def feature(oid, coordinates):
    return {
        "type": "Feature",
        "properties": {"OBJECTID_12": oid},
        "geometry": {"type": "LineString", "coordinates": coordinates},
    }


class ImporterTests(unittest.TestCase):
    @patch("tools.gis.import_arcgis.time.sleep")
    @patch("tools.gis.import_arcgis.get_json")
    def test_download_layer_paginates_until_short_page(self, get_json, _sleep):
        get_json.side_effect = [
            {"geometryType": "esriGeometryPolyline", "sourceSpatialReference": {"wkid": 2264}},
            {"features": [feature(1, [[-78.0, 35.0], [-78.1, 35.1]]), feature(2, [[-78.2, 35.2], [-78.3, 35.3]])]},
            {"features": [feature(3, [[-78.4, 35.4], [-78.5, 35.5]])]},
        ]
        fc, report = import_arcgis.download_layer("roads", ROAD_CONFIG, page_size=2, pause=0)
        self.assertEqual(len(fc["features"]), 3)
        self.assertEqual(report["featureCount"], 3)
        self.assertEqual(report["uniqueObjectIdCount"], 3)
        self.assertEqual(get_json.call_count, 3)
        self.assertEqual(get_json.call_args_list[1].args[1]["resultOffset"], 0)
        self.assertEqual(get_json.call_args_list[2].args[1]["resultOffset"], 2)

    @patch("tools.gis.import_arcgis.time.sleep")
    @patch("tools.gis.import_arcgis.get_json")
    def test_reports_duplicate_ids_and_invalid_coordinates(self, get_json, _sleep):
        get_json.side_effect = [
            {"geometryType": "esriGeometryPolyline"},
            {"features": [
                feature(7, [[-78.0, 35.0], [-78.1, 35.1]]),
                feature(7, [[-78.0, 95.0], [-78.1, 35.1]]),
                feature(8, [[-78.0, "not-a-latitude"], [-78.1, 35.1]]),
            ]},
        ]
        _fc, report = import_arcgis.download_layer("roads", ROAD_CONFIG, page_size=5, pause=0)
        self.assertEqual(report["duplicateObjectIdCount"], 1)
        self.assertEqual(report["invalidCoordinateCount"], 2)

    @patch("tools.gis.import_arcgis.get_json")
    def test_rejects_wrong_geometry_type(self, get_json):
        get_json.return_value = {"geometryType": "esriGeometryPolygon"}
        with self.assertRaisesRegex(RuntimeError, "expected esriGeometryPolyline"):
            import_arcgis.download_layer("roads", ROAD_CONFIG, page_size=10, pause=0)


if __name__ == "__main__":
    unittest.main()
