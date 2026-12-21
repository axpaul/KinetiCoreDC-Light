"""JLC DFM fixes for KinetiCoreDC-Light (run inside kicad/kicad:10.0)."""
import pcbnew, itertools, math
from pcbnew import FromMM, ToMM, VECTOR2I

F = 'KinetiCoreDC-Light.kicad_pcb'
b = pcbnew.LoadBoard(F)

# 1) Solder mask: custom-lib pads use 0.102 mm local margin -> mask webs of 0.04 mm
#    (U10 TSSOP, Q2/Q3 PowerPAK). Reduce to 0.05 mm => webs >= 0.14 mm.
n = 0
for f in b.Footprints():
    for p in f.Pads():
        if p.GetLocalSolderMaskMargin() == FromMM(0.102):
            p.SetLocalSolderMaskMargin(FromMM(0.05)); n += 1
print('mask margins changed:', n)

# 2) Move reference designators that sit on vias / pads / other silk.
CLR = FromMM(0.15)
edge = b.GetBoardEdgesBoundingBox()
vias = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T]

def side_pads(front):
    L = pcbnew.F_Cu if front else pcbnew.B_Cu
    return [p for f in b.Footprints() for p in f.Pads() if p.IsOnLayer(L)]

def silk_items(layer):
    out = []
    for d in b.GetDrawings():
        if d.GetLayer() == layer: out.append(d)
    for f in b.Footprints():
        for g in f.GraphicalItems():
            if g.GetLayer() == layer: out.append(g)
        for t in (f.Reference(), f.Value()):
            if t.IsVisible() and t.GetLayer() == layer: out.append(t)
    return out

def inflate(bb, d):
    bb = pcbnew.BOX2I(bb.GetPosition(), bb.GetSize()); bb.Inflate(d); return bb

def bad(t, obst):
    bb = inflate(t.GetBoundingBox(), CLR)
    e = inflate(edge, -FromMM(0.3))
    if not e.Contains(bb.GetOrigin()) or not e.Contains(bb.GetEnd()):
        return True
    ts = t.GetEffectiveShape(t.GetLayer())
    for o in obst:
        if o.m_Uuid.AsString()==t.m_Uuid.AsString() or not bb.Intersects(o.GetBoundingBox()): continue
        L = t.GetLayer() if o.IsOnLayer(t.GetLayer()) else (pcbnew.F_Cu if t.GetLayer()==pcbnew.F_SilkS else pcbnew.B_Cu)
        try: os_ = o.GetEffectiveHoleShape() if o.Type()==pcbnew.PCB_VIA_T else o.GetEffectiveShape(L)
        except Exception: continue
        if ts.Collide(os_, CLR): return True
    return False

moved, stuck = [], []
for f in b.Footprints():
    t = f.Reference()
    lay = t.GetLayer()
    if not t.IsVisible() or lay not in (pcbnew.F_SilkS, pcbnew.B_SilkS):
        continue
    front = lay == pcbnew.F_SilkS
    hard = vias + side_pads(front)
    t.SetPosition(t.GetPosition())
    if not bad(t, hard):
        continue
    obst = hard + [o for o in silk_items(lay) if o.m_Uuid.AsString()!=t.m_Uuid.AsString() and o.Type() in (pcbnew.PCB_FIELD_T, pcbnew.PCB_TEXT_T)]
    p0 = t.GetPosition()
    best = None
    for r in [x * 0.1 for x in range(1, 41)]:
        for a in range(0, 360, 30):
            off = VECTOR2I(FromMM(r * math.cos(math.radians(a))), FromMM(r * math.sin(math.radians(a))))
            t.SetPosition(p0 + off)
            if not bad(t, obst):
                best = p0 + off; break
        if best: break
    if best:
        t.SetPosition(best); moved.append((f.GetReference(), round(r, 1)))
    else:
        t.SetPosition(p0); stuck.append(f.GetReference())

print('moved', len(moved), moved)
print('could not place', stuck)
b.Save(F)
