import contextlib
import copy
import importlib.util
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("size_qc", ROOT / "tools/cvat_sua_kich_thuoc.py")
qc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(qc)


class SizeCorrectionTests(unittest.TestCase):
    def setUp(self):
        self.source = qc.load_document(ROOT / "nop_bai/p2/goc/1.json")
        self.profile = json.loads((ROOT / "report/qc/khoi_review_p2.json").read_text())

    def test_only_selected_track_changes_and_bottom_is_preserved(self):
        before = copy.deepcopy(self.source)
        result, edits = qc.edit_document(self.source, self.profile, ["6"])
        self.assertEqual(self.source, before)
        self.assertEqual(len(edits), 5)
        for old, new in zip(self.source["tracks"], result["tracks"]):
            if qc.get_gid(old) != "6":
                self.assertEqual(old, new)
                continue
            self.assertEqual(old["attributes"], new["attributes"])
            self.assertEqual(old["label"], new["label"])
            for a, b in zip(old["shapes"], new["shapes"]):
                self.assertEqual({k: v for k, v in a.items() if k != "points"}, {k: v for k, v in b.items() if k != "points"})
                self.assertEqual(a["points"][:2] + a["points"][3:6] + a["points"][9:], b["points"][:2] + b["points"][3:6] + b["points"][9:])
                self.assertEqual(b["points"][6:9], [2.351, 0.573, 1.926])
                self.assertAlmostEqual(a["points"][2] - a["points"][8] / 2, b["points"][2] - b["points"][8] / 2, places=10)

    def test_second_application_has_no_changes(self):
        first, _ = qc.edit_document(self.source, self.profile, ["6"])
        second, edits = qc.edit_document(first, self.profile, ["6"])
        self.assertEqual(first, second)
        self.assertEqual(edits, [])

    def test_center_anchor_does_not_move_center(self):
        profile = copy.deepcopy(self.profile)
        next(row for row in profile["changes"] if row["gid"] == "6")["anchor"] = "center"
        result, _ = qc.edit_document(self.source, profile, ["6"])
        old, new = qc.indexed_tracks(self.source)["6"], qc.indexed_tracks(result)["6"]
        self.assertEqual([s["points"][:6] for s in old["shapes"]], [s["points"][:6] for s in new["shapes"]])

    def test_explicit_bottom_is_used_only_at_named_frame(self):
        profile = copy.deepcopy(self.profile)
        next(row for row in profile["changes"] if row["gid"] == "6")["bottom_z_by_frame"] = {"3": -1.75}
        result, _ = qc.edit_document(self.source, profile, ["6"])
        old, new = qc.indexed_tracks(self.source)["6"], qc.indexed_tracks(result)["6"]
        for a, b in zip(old["shapes"], new["shapes"]):
            expected = -1.75 if a["frame"] == 3 else a["points"][2] - a["points"][8] / 2
            self.assertAlmostEqual(b["points"][2] - b["points"][8] / 2, expected, places=10)

    def test_rejects_stale_dimensions_before_mutating_source(self):
        source = copy.deepcopy(self.source)
        qc.indexed_tracks(source)["6"]["shapes"][1]["points"][6] += 0.1
        before = copy.deepcopy(source)
        with self.assertRaises(ValueError):
            qc.edit_document(source, self.profile, ["6"])
        self.assertEqual(source, before)

    def test_rejects_ambiguous_ids_and_invalid_size(self):
        duplicate = copy.deepcopy(self.source)
        duplicate["tracks"][1]["attributes"] = copy.deepcopy(duplicate["tracks"][0]["attributes"])
        with self.assertRaises(ValueError):
            qc.edit_document(duplicate, self.profile, ["6"])
        invalid = copy.deepcopy(self.profile)
        next(row for row in invalid["changes"] if row["gid"] == "6")["dimensions"] = [0, 1, 1]
        with self.assertRaises(ValueError):
            qc.edit_document(self.source, invalid, ["6"])

    def test_preview_never_changes_submission_or_original_files(self):
        protected = qc.protected_files()
        working = (ROOT / "nop_bai/p2/1.json").read_bytes()
        with tempfile.TemporaryDirectory() as temp, contextlib.redirect_stdout(io.StringIO()):
            qc.preview(self.source, self.profile, ["6"], Path(temp))
            self.assertTrue((Path(temp) / "quang_p2_de_xuat.json").exists())
        self.assertEqual(protected, qc.protected_files())
        self.assertEqual(working, (ROOT / "nop_bai/p2/1.json").read_bytes())

    def test_profile_cannot_redirect_writes_to_p1_or_original(self):
        for target in ("nop_bai/p1/1.json", "nop_bai/p2/goc/1.json", "nop_bai/p2/3.json"):
            bad = dict(self.profile, input=target)
            with self.assertRaises(ValueError):
                qc.edit_document(self.source, bad, ["6"])
            with self.assertRaises(ValueError):
                qc.export_working(None, {}, bad, [])

    def test_sdk_serialization_and_export_preserve_original(self):
        from cvat_sdk.api_client import models

        proposed, _ = qc.edit_document(self.source, self.profile, ["6"])
        names = ["Car", "Van", "Truck", "Pedestrian", "Cyclist"]
        labels = [{"id": i, "name": name, "attributes": [{"id": i * 100 + j, "name": attr}
                  for j, attr in enumerate(["occlusion", "truncated", "uncertain", "gid"], 1)]}
                  for i, name in enumerate(names, 1)]
        by_name = {label["name"]: label for label in labels}
        api = copy.deepcopy(proposed)
        for i, track in enumerate(api["tracks"], 1):
            label = by_name[track.pop("label")]
            track["id"], track["label_id"] = i, label["id"]
            specs = {a["name"]: a["id"] for a in label["attributes"]}
            track["attributes"] = [{"spec_id": specs[a["name"]], "value": a["value"]} for a in track["attributes"]]
            for shape in track["shapes"]:
                shape["attributes"] = [{"spec_id": specs[a["name"]], "value": a["value"]} for a in shape["attributes"]]
        request = models.PatchedLabeledDataRequest(version=0, tracks=[qc.indexed_tracks(api, labels)["6"]])
        self.assertEqual(len(request.to_dict()["tracks"]), 1)
        payload = json.dumps([proposed]).encode()

        class FakeTask:
            def download_backup(self, filename, **kwargs):
                with zipfile.ZipFile(filename, "w") as archive:
                    archive.writestr("annotations.json", payload)

        with tempfile.TemporaryDirectory() as temp, patch.object(qc, "ROOT", Path(temp)), contextlib.redirect_stdout(io.StringIO()):
            working = Path(temp) / self.profile["input"]
            working.parent.mkdir(parents=True)
            original = Path(temp) / self.profile["original"]
            original.parent.mkdir(parents=True)
            original.write_bytes(b"immutable-original")
            qc.export_working(FakeTask(), qc.indexed_tracks(api, labels), self.profile, labels)
            self.assertEqual(working.read_bytes(), payload)
            self.assertEqual(original.read_bytes(), b"immutable-original")


if __name__ == "__main__":
    unittest.main()
