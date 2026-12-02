"""Camera grammar for the Blender shot scripts (creator feedback 2 Dec 2026: "the 3D scenes always move by rotating").

Most shot scripts aimed the camera at a fixed point and slid the camera sideways, so every shot read as a slow orbit.
This module re-styles an existing camera function `camf(t) -> (pos, target)` (both mathutils Vectors, any units) into
one of a few distinct moves, so an episode mixes them like an edited film:

  lock   - locked-off framing (the action carries the shot), with a 3 % creep-in so it is never a dead still
  push   - straight dolly-in along the view axis: the direction never changes, only the distance (no rotation)
  pull   - the same backwards (reveal)
  truck  - camera AND target slide together, parallel to the image plane (no rotation)
  cut    - the original path is split into 2-3 framings that switch with a hard cut (gives the 2-4 s visual change
           the benchmark asks for), each held with a 3 % creep-in
  orbit  - keep the original function (allowed for the opening hero shot and the outro only)

Usage in a shot script render loop:
    from camgrammar import restyle
    camf = restyle(STYLE.get(sid, "push"), camf, dur, cuts=CUTS.get(sid))
"""

def _ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * u * (u * (u * 6 - 15) + 10)


def _creep(p, q, u, amount=0.03):
    return q + (p - q) * (1.0 - amount * _ease(u))


def restyle(style, camf, dur, cuts=None, push=0.82):
    """Return a new camera function. `cuts`: optional list of cut times (s, shot-relative) for style 'cut'."""
    dur = max(1e-3, dur)
    if style in (None, "orbit", "keep"):
        return camf

    if style == "lock":
        p0, q0 = camf(dur * 0.35)          # the framing the original move spent most time near
        return lambda t: (_creep(p0, q0, t / dur), q0)

    if style in ("push", "pull"):
        if style == "push":
            p0, q0 = camf(0.0)
        else:
            p0, q0 = camf(dur)
        d0 = (p0 - q0).length
        d1 = min((camf(dur)[0] - camf(dur)[1]).length, d0 * push) if style == "push" else d0 * push
        axis = (p0 - q0).normalized()

        def f(t):
            u = _ease(t / dur)
            if style == "pull":
                u = 1.0 - u
            return q0 + axis * (d0 + (d1 - d0) * u), q0
        return f

    if style == "truck":
        p0, q0 = camf(0.0)
        p1, _ = camf(dur)
        fwd = (q0 - p0).normalized()
        delta = p1 - p0
        delta = delta - fwd * delta.dot(fwd)   # keep only the sideways/vertical part: a slide, not a dolly
        if delta.length < 1e-6:
            delta = fwd.cross(type(fwd)((0, 0, 1))).normalized() * (q0 - p0).length * 0.12
        return lambda t: (p0 + delta * _ease(t / dur), q0 + delta * _ease(t / dur))

    if style == "cut":
        if not cuts:
            n = 3 if dur >= 7.5 else 2
            cuts = [dur * i / n for i in range(1, n)]
        edges = [0.0] + sorted(c for c in cuts if 0.4 < c < dur - 0.4) + [dur]
        holds = []
        for a, b in zip(edges, edges[1:]):
            p, q = camf(a + (b - a) * 0.85)    # where the original move was heading in this part
            holds.append((a, b, p, q))

        def f(t):
            for a, b, p, q in holds:
                if t < b or b == edges[-1]:
                    return _creep(p, q, (t - a) / max(1e-3, b - a)), q
            a, b, p, q = holds[-1]
            return p, q
        return f

    raise ValueError("unknown camera style: %s" % style)

