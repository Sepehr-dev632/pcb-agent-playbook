"""Seeded faults, invented parts. Run: python test_placement_check.py"""
import copy, os, unittest, json, subprocess, sys, tempfile
from placement_check import check


def two_pad(x, y):                      # 1.6 x 0.8 mm chip part, lying along x
    return {"side": "top", "pads": [[x - .9, y - .4, x - .4, y + .4], [x + .4, y - .4, x + .9, y + .4]],
            "body": [x - .8, y - .4, x + .8, y + .4]}


def board():
    ic = {"side": "top", "ic": True, "bypass": ["CA"], "body": [-2, -2, 2, 2],
          "pads": [[x, y, x + .3, y + .3] for x in (-2, -.8, .5, 1.7) for y in (-2, 1.7)]}
    return {"parts": {"IC1": ic, "CA": two_pad(3.75, 0), "RA": two_pad(0, 5), "RB": two_pad(0, 6.3), "RC": two_pad(0, 7.6)}}


class T(unittest.TestCase):
    def kinds(self, b):
        return [k for k, _, _ in check(b)[0]]

    def test_clean(self):
        found, n = check(board())
        self.assertEqual(found, [])
        self.assertTrue(n["clear zone"] and n["rows"])

    def test_clear_zone_pad(self):
        b = board(); b["parts"]["CA"] = two_pad(3.2, 0)
        self.assertIn("clear zone, pad", self.kinds(b))

    def test_bypass_limit_is_only_for_listed_parts(self):
        b = board(); b["parts"]["IC1"]["bypass"] = []
        b["parts"]["CA"] = two_pad(3.6, 0)          # 0.7 to 1.0 mm away
        self.assertIn("clear zone, pad", self.kinds(b))

    def test_body_closer_than_pads(self):
        b = board(); b["parts"]["IC1"]["body"] = [-2, -2.6, 2.6, 2]
        self.assertEqual(self.kinds(b), ["clear zone, body"])

    def test_other_side_is_ignored(self):
        b = board(); b["parts"]["RX"] = {**two_pad(0, 0), "side": "bottom"}
        self.assertEqual(self.kinds(b), [])

    def test_almost_in_line(self):
        b = board(); b["parts"]["RB"] = two_pad(.05, 6.3)
        self.assertEqual(set(self.kinds(b)), {"almost in line"})

    def test_unequal_pitch(self):
        b = board(); b["parts"]["RC"] = two_pad(0, 7.7)
        self.assertEqual(self.kinds(b), ["unequal pitch"])

    def test_unlisted_ic(self):
        b = board(); q = copy.deepcopy(b["parts"]["IC1"]); del q["ic"]
        for box in q["pads"] + [q["body"]]:
            box[0] += 20; box[2] += 20
        b["parts"]["QA"] = q
        self.assertEqual(self.kinds(b), ["not in IC list"])

    def test_nothing_measured_is_not_clean(self):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "p.json")
            for data, code in (({"parts": {}}, 2), (board(), 0)):
                with open(f, "w") as h:
                    json.dump(data, h)
                here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "placement_check.py")
                self.assertEqual(subprocess.run([sys.executable, here, f], capture_output=True).returncode, code)


if __name__ == "__main__":
    unittest.main()
