from build123d import *
import os, json, math
from OCP.GProp import GProp_GProps
from OCP.BRepGProp import BRepGProp
from OCP.gp import gp_Ax1, gp_Pnt, gp_Dir
from OCP.STEPControl import STEPControl_Writer, STEPControl_AsIs

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exports")
os.makedirs(OUT, exist_ok=True)

# ================= NAMED PARAMETERS (mm)  X fwd, Y left, Z up, floor Z=0 =================
BX0, BX1   = -92.0, 30.0          # rear / front face
BHW        = 94.0                 # body half width
FRONT_CH_Y = 64.0                 # front face spans |y|<=64 then angles back (deflector cheeks)
FRONT_CH_X = 6.0                  # cheek ends at x=6 on the side
REAR_CH    = 6.0                  # rear corner chamfer
BZ0, BZ1   = 13.0, 57.0
LID_T      = 3.5
FLOOR_T    = 3.5
WALL_T     = 5.0
BOT_CH, TOP_CH = 4.0, 3.0         # armour edge chamfers
ZT = BZ1 - LID_T                  # 53.5 split line
ZF = BZ0 + FLOOR_T                # 16.5
CAV_Y      = 58.0
WHEEL_R, WHEEL_W = 35.0, 22.0
WX, WZ     = -45.0, 35.0
WELL_X0, WELL_X1 = -85.0, -5.0
WELL_Y0, WELL_Y1 = 62.0, 88.0     # 6 mm outer armour wall (88..94)
WELL_R     = 8.0
DRIVE_HOLE_SP, DRIVE_BOSS_D = 17.0, 8.0
SX, SZ     = 70.0, 35.0           # weapon dead shaft
SHAFT_R    = 4.0
UP_Y0, UP_Y1 = 44.0, 58.0         # TPU upright (14 thick)
UP_R       = 22.0                 # D-nose radius around shaft
PLATE_T    = 4.0                  # 6061/G10 plate  (58..62)
FORK_T     = 2.0                  # spring-steel fork (62..64)
WMX, WMZ, WM_R, WM_PAT = 7.0, 35.0, 17.0, 19.0
TOOTH_R0   = 23.0
FORK_HOLES = [(58,20),(78,22),(58,50),(78,48)]   # bottom pair, top pair (M4)
FORK_BOT   = [(52,14),(88,10),(126,0.5),(92,22),(82,27),(50,24)]   # CCW
FORK_TOP   = [(x, 2*SZ - z) for (x, z) in reversed(FORK_BOT)]
LOBE = [(0,-12),(27,-11),(32.6,-4),(31,8),(18,14),(0,12)]

def box(x0,x1,y0,y1,z0,z1):
    ya, yb = min(y0,y1), max(y0,y1)
    return Pos((x0+x1)/2,(ya+yb)/2,(z0+z1)/2)*Box(x1-x0,yb-ya,z1-z0)
def ycyl(r,y0,y1,x,z):
    ya, yb = min(y0,y1), max(y0,y1)
    return Pos(x,(ya+yb)/2,z)*(Rot(90,0,0)*Cylinder(r,yb-ya))
def zcyl(r,z0,z1,x,y):
    return Pos(x,y,(z0+z1)/2)*Cylinder(r,z1-z0)
def xz_prism(sk, y0, y1):
    ya, yb = min(y0,y1), max(y0,y1)
    return Pos(0,yb,0)*(Rot(90,0,0)*extrude(sk, amount=yb-ya))
def well_cutter(sg, z0, z1):
    c = box(WELL_X0, WELL_X1, sg*WELL_Y0, sg*WELL_Y1, z0, z1).solids()[0]
    return c.fillet(WELL_R, c.edges().filter_by(Axis.Z))

# ================= OUTER HULL (one sculpted shape, split into tub + lid) =================
PLAN = [(BX1,-FRONT_CH_Y),(BX1,FRONT_CH_Y),(FRONT_CH_X,BHW),(BX0+REAR_CH,BHW),(BX0,BHW-REAR_CH),
        (BX0,-BHW+REAR_CH),(BX0+REAR_CH,-BHW),(FRONT_CH_X,-BHW)]
hull = Pos(0,0,BZ0)*extrude(Polygon(*PLAN, align=None), amount=BZ1-BZ0)
hull = hull.solids()[0]
not_front = lambda e: abs(e.center().X - BX1) > 0.1
hull = hull.chamfer(BOT_CH, None, [e for e in hull.faces().sort_by(Axis.Z)[0].edges() if not_front(e)])
hull = hull.chamfer(TOP_CH, None, [e for e in hull.faces().sort_by(Axis.Z)[-1].edges() if not_front(e)])

body = hull & box(BX0-5, BX1+5, -BHW-5, BHW+5, BZ0-1, ZT)
lid  = hull & box(BX0-5, BX1+5, -BHW-5, BHW+5, ZT, BZ1+1)

# ---- tub cavities ----
body = body - box(BX0+WALL_T, BX1-WALL_T, -CAV_Y, CAV_Y, ZF, ZT+1)
POCKET = [(0,WELL_Y0),(25,WELL_Y0),(4.4,WELL_Y1),(0,WELL_Y1)]      # hidden cheek lightening
for sg in (1,-1):
    pk = Pos(0,0,ZF)*extrude(Polygon(*[(x, sg*y) for x,y in POCKET], align=None), amount=ZT-ZF+1)
    body = body - pk
    body = body - well_cutter(sg, BZ0-1, ZT+1)
    body = body - ycyl(16, sg*(BHW-1.5), sg*(BHW+1), WX, WZ)       # recessed hub-cap on armour

# ---- uprights (D-nose) + internal structure ----
D_SK = Pos((BX1+SX)/2, SZ)*Rectangle(SX-BX1, BZ1-BZ0) + Pos(SX, SZ)*Circle(UP_R)
adds = []
for sg in (1,-1):
    up = xz_prism(D_SK, sg*UP_Y0, sg*UP_Y1).solids()[0]
    yo = sg*UP_Y1
    up = up.chamfer(2.0, None, [e for e in up.edges() if abs(e.center().Y-yo)<0.1 and e.center().X > BX1+0.5])
    adds.append(up)
    adds.append(box(5, BX1, sg*UP_Y0, sg*UP_Y1, BZ0, ZT))
    for ya,yb in ((14,20),(40,46)):
        adds.append(box(WX-15, WX+15, sg*ya, sg*yb, BZ0, WZ) - ycyl(12.7, sg*(ya-1), sg*(yb+1), WX, WZ))
adds.append(box(-12, BX1-WALL_T, 8, 13, BZ0, ZT))
adds.append(box(6, 8, -CAV_Y, -4, BZ0, 36))
for sg in (1,-1):
    adds.append(zcyl(4.0, BZ0, ZT, -70, sg*57))                             # lid-screw bosses
for a in adds:
    body = body + a

body = body - box(BX1-WALL_T-1, BX1+1, 33, 43.5, ZF+0.5, ZT+1)          # belt slot
body = body - ycyl(SHAFT_R+0.2, -70, 70, SX, SZ)
for (x,z) in FORK_HOLES:
    body = body - ycyl(2.15, -70, 70, x, z)
for sg in (1,-1):
    body = body - ycyl(DRIVE_BOSS_D/2, sg*55, sg*64, WX, WZ)
    for dx in (-DRIVE_HOLE_SP/2, DRIVE_HOLE_SP/2):
        body = body - ycyl(1.7, sg*55, sg*64, WX+dx, WZ)
body = body - ycyl(6.0, 7, 14, WMX, WMZ)
for dx in (-WM_PAT/2, WM_PAT/2):
    for dz in (-WM_PAT/2, WM_PAT/2):
        body = body - ycyl(1.7, 7, 14, WMX+dx, WMZ+dz)
LID_SCREWS = [(-89.5,40),(-89.5,-40),(-89.5,0),(27.5,20),(27.5,-20),(27.5,50),(27.5,-50),
              (-70,57),(-70,-57),(0,91),(0,-91)]
for (x,y) in LID_SCREWS:
    body = body - zcyl(1.25, ZT-10, ZT+1, x, y)

# ================= LID: vents, wheel slots, engraved name + hazard =================
for sg in (1,-1):
    lid = lid - well_cutter(sg, ZT-1, BZ1+1)
for (x,y) in LID_SCREWS:
    lid = lid - zcyl(1.7, ZT-1, BZ1+1, x, y)
lid = lid - box(-76, -62, -9, 9, ZT-1, BZ1+1)                             # removable link
for x in (-4, 2, 8, 14, 20):                                                # weapon-motor vents
    v = box(x-1.5, x+1.5, 16, 32, ZT-1, BZ1+1).solids()[0]
    lid = lid - v
txt = Pos(-30, 0, BZ1-0.8)*extrude(Rot(0,0,-90)*Text("RAGE", font_size=22, font="Arial Black"), amount=2)
lid = lid - txt
tri = Pos(-30, 0, BZ1-0.8)*extrude(Pos(0,-42)*Rot(0,0,90)*RegularPolygon(11, 3), amount=2)
lid = lid - tri

# ================= METAL: D-plates + hinged forks =================
plates, forks = [], []
for sg in (1,-1):
    p = xz_prism(D_SK, sg*UP_Y1, sg*(UP_Y1+PLATE_T))
    p = p - ycyl(SHAFT_R+0.1, -70, 70, SX, SZ) - ycyl(6, -70, 70, 44, 35)
    for (x,z) in FORK_HOLES:
        p = p - ycyl(2.15, -70, 70, x, z)
    plates.append(p)
    for pts in (FORK_BOT, FORK_TOP):
        f = xz_prism(Polygon(*pts, align=None), sg*(UP_Y1+PLATE_T), sg*(UP_Y1+PLATE_T+FORK_T))
        for (x,z) in FORK_HOLES:
            f = f - ycyl(2.15, -70, 70, x, z)
        forks.append(f)

# ================= EGGBEATER =================
lobe = Polygon(*LOBE, align=None)
plate2d = Circle(15) + lobe + Rot(0,0,180)*lobe - Circle(11.0)
tooth2d = (lobe - Circle(TOOTH_R0)) + Rot(0,0,180)*(lobe - Circle(TOOTH_R0))
def zext(sk, z0, z1):
    return Pos(0,0,z0)*extrude(sk, amount=z1-z0)
beater_local = zext(plate2d, 35, 43) + zext(plate2d, -35, -27) + zext(tooth2d, -27, 35)
pulley_local = zext(Circle(16) - Circle(6), -43, -35) - Pos(0,0,-39)*Torus(16, 1.6)
T = Pos(SX,0,SZ)*Rot(90,0,0)
beater, pulley = T*beater_local, T*pulley_local
bearings = [ycyl(11,-43,-36,SX,SZ)-ycyl(SHAFT_R,-44,-35,SX,SZ), ycyl(11,28,35,SX,SZ)-ycyl(SHAFT_R,27,36,SX,SZ)]
washers  = [ycyl(7,-44,-43,SX,SZ)-ycyl(SHAFT_R,-45,-42,SX,SZ), ycyl(7,43,44,SX,SZ)-ycyl(SHAFT_R,42,45,SX,SZ)]
shaft = ycyl(SHAFT_R,-62,62,SX,SZ) + ycyl(6.5,-66.5,-62,SX,SZ) + ycyl(6.5,62,68,SX,SZ)

# ================= DRIVE + ELECTRONICS (reference) =================
tyres, hubs, gms = [], [], []
for sg in (1,-1):
    tyres.append(ycyl(WHEEL_R, sg*64, sg*86, WX, WZ) - ycyl(18, sg*63, sg*87, WX, WZ))
    hubs.append(ycyl(18, sg*64, sg*86, WX, WZ) - ycyl(2, sg*63, sg*87, WX, WZ))
    gms.append(ycyl(12.5, sg*36, sg*58, WX, WZ) + ycyl(12.2, sg*4, sg*36, WX, WZ) + ycyl(2, sg*58, sg*70, WX, WZ))
wmotor  = ycyl(WM_R, 13, 35, WMX, WMZ)
mpulley = ycyl(8, 35, 43, WMX, WMZ)
battery = box(-28, 3, -57, -3, ZF, ZF+27)
esc_l = box(9, 24, -42, -24, ZF, ZF+8); esc_r = box(9, 24, -22, -5, ZF, ZF+8)
esc_w = box(-85, -62, -50, -12, ZF, ZF+9); rx = box(-85, -62, 12, 40, ZF, ZF+10)
link  = box(-75, -63, -8, 8, ZF, ZT)

def tag(s, n, c):
    s.label = n; s.color = Color(c); return s
parts = [tag(body,"Body_TPU","gray15"), tag(lid,"Lid_TPU","gray25"),
         tag(beater,"Eggbeater","gold"), tag(pulley,"WeaponPulley","orange"), tag(shaft,"DeadShaft_M8","silver"),
         tag(wmotor,"WeaponMotor_2807","orangered"), tag(mpulley,"MotorPulley","orange"),
         tag(battery,"LiPo_4S","yellow"), tag(esc_l,"DriveESC_L","blue"), tag(esc_r,"DriveESC_R","blue"),
         tag(esc_w,"WeaponESC","navy"), tag(rx,"RX","green"), tag(link,"XT30_Link","red")]
for i,p in enumerate(plates): parts.append(tag(p, f"DPlate_{i}", "lightsteelblue"))
for i,f in enumerate(forks):  parts.append(tag(f, f"Fork_{i}", "darkslategray"))
for i,b in enumerate(bearings): parts.append(tag(b, f"Bearing608_{i}", "lightgray"))
for i,w in enumerate(washers):  parts.append(tag(w, f"Washer_{i}", "silver"))
for i in range(2):
    parts += [tag(tyres[i], f"Tyre_{i}", "darkorange"), tag(hubs[i], f"Hub_{i}", "silver"), tag(gms[i], f"JGA25_{i}", "gold")]
result = Compound(children=parts)

# ================= EXPORTS =================
def export_step(shape, path):
    w = STEPControl_Writer(); w.Transfer(shape.wrapped, STEPControl_AsIs); print("STEP", os.path.basename(path), int(w.Write(path)))
export_stl(body, os.path.join(OUT,"RAGE2_body_TPU.stl"), tolerance=0.02, angular_tolerance=0.1)
export_stl(lid,  os.path.join(OUT,"RAGE2_lid_TPU.stl"),  tolerance=0.02, angular_tolerance=0.1)
export_step(body, os.path.join(OUT,"RAGE2_body_TPU.step"))
export_step(lid,  os.path.join(OUT,"RAGE2_lid_TPU.step"))
export_step(Compound(list(beater.solids())+list(pulley.solids())), os.path.join(OUT,"RAGE2_eggbeater.step"))
export_step(Compound([s for p in plates for s in p.solids()]), os.path.join(OUT,"RAGE2_D_plates_6061.step"))
export_step(Compound([s for f in forks for s in f.solids()]), os.path.join(OUT,"RAGE2_forks_springsteel.step"))

props = GProp_GProps(); BRepGProp.VolumeProperties_s(beater_local.wrapped, props)
I = props.MomentOfInertia(gp_Ax1(gp_Pnt(0,0,0), gp_Dir(0,0,1)))*7.85e-12
w = 10500*2*math.pi/60
rep = dict(body_g=body.volume*1.21e-3, lid_g=lid.volume*1.21e-3, plates_g=sum(p.volume for p in plates)*2.70e-3,
           forks_g=sum(f.volume for f in forks)*7.85e-3, beater_g=beater_local.volume*7.85e-3,
           energy_J=0.5*I*w*w, body_solids=len(body.solids()), lid_solids=len(lid.solids()))
print("REPORT", json.dumps({k: round(v,1) for k,v in rep.items()}))
