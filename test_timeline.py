import unittest
from storyboard_guard import validate_timeline
def scene(a,b):
    return dict(start_ms=a,end_ms=b,spoken_idea="Show the process",visual_explanation="Reveal the next step",before_state="Hidden step",after_state="Visible step",visual_role="demonstration",geometry_role="diagram",uses_3d=False,protected_text_bounds=[[100,200,800,100]],motion_envelope=[[100,400,800,500]])
class Tests(unittest.TestCase):
    def test_valid(self):self.assertFalse(validate_timeline({"scenes":[scene(0,500),scene(500,1000)]},1000)["approved"])
    def test_gap_overlap(self):
        for a in (499,501):
            with self.assertRaises(ValueError):validate_timeline({"scenes":[scene(0,500),scene(a,1000)]},1000)
    def test_incomplete(self):
        with self.assertRaises(ValueError):validate_timeline({"scenes":[scene(0,900)]},1000)
    def test_bad_type(self):
        with self.assertRaises(ValueError):validate_timeline({"scenes":[scene(False,1000)]},1000)