# HEX4D415A Storyboard Guard

A small, dependency-free Python library for deterministic storyboard preflight checks. Extracted from the HEX4D415A local media workflow and adapted into a standalone module. Open-source component of the proposed AI Visual Quality Inspector product.

## What it checks

- Explicit scene purpose and declared before/after states.
- 1080 x 1920 frame bounds; text safe area x=72..1008, y=100..1650.
- Axis-aligned intersections between protected text and declared motion envelopes.
- Explicit 3D choice and a documented reason for depth when 3D is used.

## Usage (Python 3.12+)

Download the release source or clone this repository. From the repository directory:

```python
from storyboard_guard import validate_plan

plan = {"scenes": [{
    "spoken_idea": "Explain motion",
    "visual_explanation": "Move a square",
    "before_state": "Square left",
    "after_state": "Square right",
    "visual_role": "demonstration",
    "geometry_role": "diagram",
    "uses_3d": False,
    "protected_text_bounds": [[100, 200, 880, 120]],
    "motion_envelope": [[120, 500, 840, 500]]
}]}
validate_plan(plan)  # returns the same plan; invalid input raises ValueError
```

Run tests: `python -m unittest -v`.

## Limits

This checks declared metadata, not pixels, audio, generated video, actual geometry, or scientific accuracy. Text changes are string comparisons, not semantic understanding. It does not sanitize untrusted content, certify accessibility, or replace final-frame inspection. Supply bounded JSON-compatible inputs. No models, assets, credentials or external services are included. No runtime third-party dependencies. Not a complete commercial visual inspector.

## License

Apache-2.0. See LICENSE. Brand names are not licensed for endorsement.

## Commercial roadmap

AI Visual Quality Inspector: planned USD 149 per workstation, perpetual license for a specified major version. The commercial product is not yet released or offered for purchase. This free module does not require payment.
## 0.2.0-beta.1: validate_timeline checks contiguous integer millisecond scene timing, bounded scene/layout counts and complete declared coverage. No visual approval or rendered-frame measurement.
