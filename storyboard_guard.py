"""Storyboard review gate for future AI education. No media generation."""
import math
ROLES={"demonstration","cause_effect","comparison","verification","navigation","typographic_emphasis"}
GEOMETRY={"none","diagram","actual_object","spatial_mechanism"}
def box(v):
    if not isinstance(v,list) or len(v)!=4 or any(type(x) not in (int,float) or not (-1e9 <= x <= 1e9) or not math.isfinite(x) for x in v):raise ValueError("invalid bounds")
    x,y,w,h=v
    if min(x,y)<0 or min(w,h)<=0 or x+w>1080 or y+h>1920:raise ValueError("out of frame")
    return x,y,w,h
def overlaps(a,b):
    x,y,w,h=box(a);X,Y,W,H=box(b)
    return x<X+W and X<x+w and y<Y+H and Y<y+h
def validate_scene(s):
    if not isinstance(s,dict):raise ValueError("scene must be an object")
    for k in ("spoken_idea","visual_explanation","before_state","after_state"):
        if not isinstance(s.get(k),str) or len(s[k].strip())<4:raise ValueError("missing "+k)
    if s["before_state"].strip().casefold()==s["after_state"].strip().casefold():raise ValueError("no semantic change")
    if s.get("visual_role") not in ROLES or s.get("geometry_role") not in GEOMETRY:raise ValueError("unsupported visual purpose")
    if s.get("uses_3d") is True:
        if s["geometry_role"] not in ("actual_object","spatial_mechanism"):raise ValueError("decorative 3D rejected")
        if len(str(s.get("depth_necessity","")).strip())<20:raise ValueError("explain why depth is necessary")
    elif s.get("uses_3d") is not False:raise ValueError("explicit geometry choice required")
    protected=s.get("protected_text_bounds");moving=s.get("motion_envelope")
    if not isinstance(protected,list) or not protected or not isinstance(moving,list):raise ValueError("layout bounds required")
    for a in protected:
        x,y,w,h=box(a)
        if x<72 or y<100 or x+w>1008 or y+h>1650:raise ValueError("text outside review safe area")
        for b in moving:
            if overlaps(a,b):raise ValueError("moving element intersects protected text")
    return s
def validate_plan(doc):
    if not isinstance(doc,dict) or not isinstance(doc.get("scenes"),list) or not doc["scenes"]:raise ValueError("nonempty scenes required")
    for s in doc["scenes"]:validate_scene(s)
    return doc
def schema_fields():
    bounds={"type":"array","minItems":4,"maxItems":4,"items":{"type":"number"}}
    return {**{k:{"type":"string"} for k in ("spoken_idea","visual_explanation","before_state","after_state","depth_necessity")},"visual_role":{"type":"string","enum":sorted(ROLES)},"geometry_role":{"type":"string","enum":sorted(GEOMETRY)},"uses_3d":{"type":"boolean"},"protected_text_bounds":{"type":"array","items":bounds,"minItems":1},"motion_envelope":{"type":"array","items":bounds}}
def selftest():
    base={"spoken_idea":"Specify the audience","visual_explanation":"Populate the audience field","before_state":"Audience unspecified","after_state":"Audience selected","visual_role":"demonstration","geometry_role":"diagram","uses_3d":False,"depth_necessity":"","protected_text_bounds":[[100,200,880,120]],"motion_envelope":[[120,500,840,500]]}
    validate_scene(base)
    for s in [dict(base,uses_3d=True),dict(base,motion_envelope=[[120,250,300,300]]),dict(base,after_state=base["before_state"]),dict(base,protected_text_bounds=[[20,200,880,120]])]:
        try:validate_scene(s)
        except ValueError:pass
        else:raise AssertionError("invalid scene accepted")
    validate_scene(dict(base,uses_3d=True,geometry_role="spatial_mechanism",depth_necessity="Depth demonstrates occlusion between physical layers"))
    return {"selftest":"PASS","checks":6,"scope":"declared storyboard bounds and purpose; final frame inspection still required"}
if __name__=="__main__":
    import json
    print(json.dumps(selftest()))


def validate_timeline(doc,duration):
    """Check contiguous, explicit millisecond scene ranges; no rendered-frame claims."""
    if type(duration) is not int or not 1<=duration<=3600000:raise ValueError("invalid duration")
    if not isinstance(doc,dict) or not isinstance(doc.get("scenes"),list) or not 1<=len(doc["scenes"])<=500:raise ValueError("invalid scene count")
    end=0
    for scene in doc["scenes"]:
        if not isinstance(scene,dict):raise ValueError("scene required")
        start,stop=scene.get("start_ms"),scene.get("end_ms")
        if type(start) is not int or type(stop) is not int or start!=end or not start<stop<=duration:raise ValueError("gap, overlap or invalid timing")
        if any(not isinstance(scene.get(k),list) or len(scene[k])>100 for k in ("protected_text_bounds","motion_envelope")):raise ValueError("invalid bounds count")
        validate_scene(scene)
        end=stop
    if end!=duration:raise ValueError("incomplete timeline")
    return {"scene_count":len(doc["scenes"]),"duration_ms":duration,"declared_layout_valid":True,"approved":False}
