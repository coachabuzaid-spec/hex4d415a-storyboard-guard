import unittest
from storyboard_guard import validate_scene, validate_plan, box, overlaps, selftest

def sample():
    return dict(spoken_idea="Explain motion",visual_explanation="Move the square",before_state="Square left",after_state="Square right",visual_role="demonstration",geometry_role="diagram",uses_3d=False,protected_text_bounds=[[100,200,880,120]],motion_envelope=[[120,500,840,500]])

class GuardTests(unittest.TestCase):
    def test_original(self): self.assertEqual(selftest()["checks"],6)
    def test_valid(self): self.assertEqual(validate_plan({"scenes":[sample()]})["scenes"],[sample()])
    def test_bad_plan(self):
        for p in (None,{},{"scenes":[]},{"scenes":None},{"scenes":[None]}):
            with self.subTest(p=p), self.assertRaises(ValueError): validate_plan(p)
    def test_bounds(self):
        for b in ([0,0,1,0],[0,0,True,1],[0,0,float("nan"),1],[0,0,10**1000,1],[0,0,1081,1]):
            with self.subTest(b=b), self.assertRaises(ValueError): box(b)
    def test_touching_edges(self): self.assertFalse(overlaps([0,0,10,10],[10,0,10,10]))
    def test_movement(self):
        for b in ([100,200,1,1],[0,0,0,0]):
            with self.subTest(b=b), self.assertRaises(ValueError): validate_scene(dict(sample(),motion_envelope=[b]))
    def test_reject_decorative_3d(self):
        with self.assertRaises(ValueError): validate_scene(dict(sample(),uses_3d=True))
    def test_valid_3d(self):
        validate_scene(dict(sample(),uses_3d=True,geometry_role="actual_object",depth_necessity="Show the relative position of two physical objects"))
    def test_explicit_boolean(self):
        with self.assertRaises(ValueError): validate_scene(dict(sample(),uses_3d=1))
    def test_safe_area(self):
        with self.assertRaises(ValueError): validate_scene(dict(sample(),protected_text_bounds=[[71,100,100,100]]))
    def test_semantic_change(self):
        with self.assertRaises(ValueError): validate_scene(dict(sample(),after_state=" SQUARE LEFT "))
if __name__=="__main__": unittest.main()