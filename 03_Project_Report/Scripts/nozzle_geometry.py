"""Geometria di un ugello ispirato alla camera di combustione principale (MCC) dell'RS-25.

Dati reali usati:
  - contrazione 3 e rapporto d'area 5 a fine camera (Pizzarelli et al., JPC 2012, Sapienza)
  - lunghezza faccia iniettore -> gola = 1.40 Dt (SSME 15.222 in, modello LTMCC cryo-rocket.com)
  - il divergente della camera e' il primo tratto della campana Rao dell'ugello completo
    (eps 69.5, lunghezza 80 %), troncata dove eps = 5
Metodo standard (Rao 1960; Sutton; Huzel & Huang): raccordi di gola 1.5 Rt / 0.382 Rt,
parabola (Bezier quadratica) con theta_n / theta_e dal grafico di Rao 1961 (valori digitalizzati
da github.com/ravi4ram/Bell-Nozzle: verificarli su un manuale).
Ipotesi (non RS-25): convergente 30 deg, raccordo cilindro-cono 1 Rt.
Profilo continuo in tangenza (G1) in tutti i raccordi.

Uso:  python3 nozzle_geometry.py --out out                          -> gola D30 (progetto)
      python3 nozzle_geometry.py --rt 7.5 --lc 2.0 --zstart 9 --height 60 --out out -> piano B (gola D15)
      python3 nozzle_geometry.py --beta 0 --out out                 -> canali assiali (piano B CAD)
"""
import argparse, csv, math, os

p = argparse.ArgumentParser()
p.add_argument("--rt", type=float, default=15.0, help="raggio di gola [mm] (15 -> gola D30)")
p.add_argument("--n", type=int, default=8, help="numero canali")
p.add_argument("--beta", type=float, default=25.0, help="angolo d'elica rispetto al meridiano [deg]")
p.add_argument("--out", default=".", help="cartella dei CSV")
p.add_argument("--eps-full", type=float, default=69.5, help="eps dell'ugello completo (RS-25: 69.5)")
p.add_argument("--lc", type=float, default=1.40, help="lunghezza iniettore-gola / diametro di gola (SSME 1.40)")
p.add_argument("--conv", type=float, default=30.0, help="semiangolo convergente [deg]")
p.add_argument("--height", type=float, default=120.0, help="altezza del pezzo [mm]: la campana RS-25 viene tagliata qui (faccia piatta)")
p.add_argument("--zstart", type=float, default=8.5, help="quota porte di ingresso [mm]")
a = p.parse_args()

# ---------------- parametri ----------------
RT = a.rt
CR, EPS = 3.0, 5.0                     # RS-25 MCC: contrazione 3, fine camera eps = 5 (Pizzarelli 2012)
EPS_FULL = a.eps_full                  # ugello completo RS-25: la camera e' il primo tratto della sua campana
RC, RE = RT * math.sqrt(CR), RT * math.sqrt(EPS)
LC = a.lc * 2 * RT                     # faccia iniettore -> gola: SSME 15.222 in / Dt 10.87 in = 1.40 Dt
TH_C = math.radians(a.conv)            # semiangolo convergente (non pubblicato: pratica corrente 30 deg)
R_UP, R_DN = 1.5 * RT, 0.382 * RT      # raccordi di gola (Rao)
R_FIL = 1.0 * RT                       # raccordo cilindro-cono

# angoli di Rao (curve digitalizzate dal grafico di Rao 1961, lunghezza 80 %)
_AR  = [4, 5, 10, 20, 30, 40, 50, 100]
_TN  = [21.5, 23.0, 26.3, 28.8, 30.0, 31.0, 31.5, 33.5]
_TE  = [14.0, 13.0, 11.0, 9.0, 8.5, 8.0, 7.5, 7.0]
def _interp(x, xs, ys):
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            return ys[i] + (ys[i + 1] - ys[i]) * (x - xs[i]) / (xs[i + 1] - xs[i])
    raise ValueError("eps fuori tabella")
TH_N = math.radians(_interp(EPS_FULL, _AR, _TN))
TH_E = math.radians(_interp(EPS_FULL, _AR, _TE))
RE_FULL = RT * math.sqrt(EPS_FULL)
LN = 0.8 * (math.sqrt(EPS_FULL) - 1) * RT / math.tan(math.radians(15))  # campana completa, da gola
FL_T = 6.0                             # spessore flangia
T_I, D_CH, T_O = 2.0, 3.5, 2.0         # pelle interna, canale (goccia), pelle esterna
T_W = T_I + D_CH + T_O                 # parete sagomata costante
FL_R = RC + T_W + 10.0                 # raggio esterno flangia
N, BETA = a.n, math.radians(a.beta)

# ---------------- profilo interno (r, z), z = 0 faccia iniettore ----------------
def build_profile():
    zt = LC
    # a monte della gola, procedendo all'indietro
    r2 = RT + R_UP * (1 - math.cos(TH_C)); z2 = zt - R_UP * math.sin(TH_C)      # D
    rC = RC - R_FIL * (1 - math.cos(TH_C))                                         # C (fine raccordo)
    z1 = z2 - (rC - r2) / math.tan(TH_C)
    zB = z1 - R_FIL * math.sin(TH_C)                                               # B (fine cilindro)
    if zB <= 0:
        raise ValueError("camera troppo corta per cono/raccordi: aumenta --lc")
    pts = [(RC, zB * i / 40) for i in range(41)]
    for i in range(1, 21):
        ph = TH_C * i / 20
        pts.append((RC - R_FIL * (1 - math.cos(ph)), zB + R_FIL * math.sin(ph)))
    for i in range(1, 31):
        pts.append((rC - (rC - r2) * i / 30, z1 + (z2 - z1) * i / 30))
    for i in range(1, 31):
        ph = TH_C * (1 - i / 30)
        pts.append((RT + R_UP * (1 - math.cos(ph)), zt - R_UP * math.sin(ph)))
    for i in range(1, 21):
        ph = TH_N * i / 20
        pts.append((RT + R_DN * (1 - math.cos(ph)), zt + R_DN * math.sin(ph)))
    rN, zN = pts[-1]
    zE = zt + LN
    zq = (RE_FULL - rN + math.tan(TH_N) * zN - math.tan(TH_E) * zE) / (math.tan(TH_N) - math.tan(TH_E))
    rq = rN + math.tan(TH_N) * (zq - zN)
    # campana completa RS-25 troncata dove r = RE (eps = 5): fine della camera
    t = 0.0
    while True:
        t += 1e-4
        z = (1-t)**2*zN + 2*(1-t)*t*zq + t*t*zE
        if z >= a.height + 15.0:      # 15 mm in piu' per un offset esterno pulito, poi si taglia
            break
    t_cut = t
    for i in range(1, 121):
        tt = t_cut * i / 120
        pts.append(((1-tt)**2*rN + 2*(1-tt)*tt*rq + tt*tt*RE_FULL,
                    (1-tt)**2*zN + 2*(1-tt)*tt*zq + tt*tt*zE))
    geo = dict(zB=zB, C=(rC, z1), D=(r2, z2), N=(rN, zN), Q=(rq, zq), Efull=(RE_FULL, zE), t_cut=t_cut)
    return pts, zt, pts[-1][1], geo

prof, ZT, ZE, GEO = build_profile()


def normals(pts):
    """normale verso l'esterno del metallo (lontano dall'asse/gas)"""
    out = []
    for i in range(len(pts)):
        a_ = pts[max(i-1, 0)]; b_ = pts[min(i+1, len(pts)-1)]
        dr, dz = b_[0]-a_[0], b_[1]-a_[1]
        L = math.hypot(dr, dz)
        out.append((dz/L, -dr/L))      # ruota tangente di -90 deg
    return out

NRM = normals(prof)
outer = [(r + T_W*nr, z + T_W*nz) for (r, z), (nr, nz) in zip(prof, NRM)]

def clip_z(poly, H):
    """tiene i punti con z <= H e aggiunge il punto interpolato esattamente a z = H"""
    out = []
    for P, Q_ in zip(poly, poly[1:]):
        if P[1] <= H:
            out.append(P)
        if (P[1] - H) * (Q_[1] - H) < 0:
            s = (H - P[1]) / (Q_[1] - P[1])
            out.append((P[0] + s*(Q_[0]-P[0]), H))
            break
    return out

H_PART = a.height
prof_ext = prof                      # profilo prolungato (serve solo per l'offset)
outer = clip_z(outer, H_PART)        # faccia d'uscita piatta a z = H
prof = clip_z(prof, H_PART)
NRM = normals(prof)
ZE = H_PART
RE_CUT = prof[-1][0]
EPS_CUT = (RE_CUT / RT) ** 2
_i = len(prof) - 1
def _bez_at_z(Ht):
    """punto e angolo di parete (dall'asse) esatti della campana a quota Ht"""
    rN_, zN_ = GEO['N']; rq_, zq_ = GEO['Q']; rE_, zE_ = GEO['Efull']
    lo, hi = 0.0, 1.0
    for _ in range(80):
        t = 0.5*(lo+hi)
        z = (1-t)**2*zN_ + 2*(1-t)*t*zq_ + t*t*zE_
        lo, hi = (t, hi) if z < Ht else (lo, t)
    r = (1-t)**2*rN_ + 2*(1-t)*t*rq_ + t*t*rE_
    dr = 2*(1-t)*(rq_-rN_) + 2*t*(rE_-rq_); dz = 2*(1-t)*(zq_-zN_) + 2*t*(zE_-zq_)
    return r, math.degrees(math.atan2(dr, dz))
RE_CUT, TH_EXIT = _bez_at_z(H_PART)
EPS_CUT = (RE_CUT / RT) ** 2
# quota dove finisce la camera vera (eps = 5): giunto camera / estensione
def _bez_at_r(Rt_):
    rN_, zN_ = GEO['N']; rq_, zq_ = GEO['Q']; rE_, zE_ = GEO['Efull']
    lo, hi = 0.0, 1.0
    for _ in range(80):
        t = 0.5*(lo+hi)
        r = (1-t)**2*rN_ + 2*(1-t)*t*rq_ + t*t*rE_
        lo, hi = (t, hi) if r < Rt_ else (lo, t)
    return (1-t)**2*zN_ + 2*(1-t)*t*zq_ + t*t*zE_
Z_MCC = _bez_at_r(RE)


def dist_to(poly, P):
    best = 1e9
    for (r1, z1), (r2, z2) in zip(poly, poly[1:]):
        dr, dz = r2-r1, z2-z1
        L2 = dr*dr+dz*dz
        t = 0 if L2 == 0 else max(0, min(1, ((P[0]-r1)*dr+(P[1]-z1)*dz)/L2))
        best = min(best, math.hypot(P[0]-r1-t*dr, P[1]-z1-t*dz))
    return best

# parete esterna "rifilata": scarta i punti dell'offset che si ribaltano dove un raccordo
# ha raggio < T_W (raccordo a valle della gola) -> in CAD diventa uno spigolo esterno
outer_trim = [P for P in outer if dist_to(prof_ext, P) > T_W - 0.02]
outer_chk = outer_trim + [prof[-1]]      # chiude con la faccia d'uscita piatta
# ---------------- canale: offset normale + elica a beta costante ----------------
OFF = T_I + D_CH/2
z_start = a.zstart                  # porte d'ingresso nel tratto cilindrico, sopra la flangia
z_end = ZE - 6.0                     # sotto la faccia d'uscita (selezione sul profilo)
chan_m = [(r + OFF*nr, z + OFF*nz) for (r, z), (nr, nz) in zip(prof, NRM) if z_start <= z <= z_end]
theta, s_len, pts3d = 0.0, 0.0, []
for i, (r, z) in enumerate(chan_m):
    if i:
        r0, z0 = chan_m[i-1]
        ds = math.hypot(r-r0, z-z0)
        theta += math.tan(BETA) * ds / (0.5*(r+r0))
        s_len += ds / math.cos(BETA)
    pts3d.append((r*math.cos(theta), r*math.sin(theta), z, r, theta))

# angolo massimo dalla verticale (sbalzo) lungo il canale
def wall_angle(i):
    a_ = prof[max(i-1, 0)]; b_ = prof[min(i+1, len(prof)-1)]
    return math.atan2(abs(b_[0]-a_[0]), b_[1]-a_[1])
max_overhang = max(math.degrees(math.acos(math.cos(wall_angle(i))*math.cos(BETA)))
                   for i, (r, z) in enumerate(prof) if z_start <= z <= z_end)
max_wall = max(math.degrees(wall_angle(i)) for i in range(len(prof)))

# passo/costola minima (alla gola)
r_ch_t = RT + OFF
foot = D_CH / math.cos(BETA)
rib_min = 2*math.pi*r_ch_t/N - foot

# ---------------- volume / massa ----------------
poly = [(0, 0)]  # non usato
sec = prof[:] + outer_trim[::-1]
# flangia: rettangolo da RC a FL_R, z 0..FL_T (fuori dalla parete)
def revolve_vol(polygon):
    A = 0; V = 0
    for (r1, z1), (r2, z2) in zip(polygon, polygon[1:] + polygon[:1]):
        cr = r1*z2 - r2*z1
        V += (r1 + r2) * cr
    return abs(V) * math.pi / 3   # 2*pi*int r dA
V_wall = revolve_vol(sec)
r_o0 = outer[0][0]
V_fl = math.pi*(FL_R**2 - r_o0**2)*FL_T
V_ch = N * math.pi*(D_CH/2)**2 * 1.1 * s_len
V = V_wall + V_fl - V_ch
mass = V/1000 * 1.27

# Mach di uscita (gamma 1.4) per eps
def mach(eps, g=1.4):
    lo, hi = 1.0001, 10
    for _ in range(100):
        M = 0.5*(lo+hi)
        A = (1/M)*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1)))
        lo, hi = (M, hi) if A < eps else (lo, M)
    return M
Me = mach(EPS_CUT)
pe_p0 = (1 + 0.2*Me*Me)**-3.5

print(f"== Ugello camera RS-25 in scala: gola D{2*RT:.1f} mm ==")
print(f"Camera D{2*RC:.2f}  gola D{2*RT:.2f}  fine camera RS-25 D{2*RE:.2f} (eps=5) a z={Z_MCC:.2f}")
print(f"Uscita pezzo D{2*RE_CUT:.2f} (eps={EPS_CUT:.2f}) a z={H_PART:.2f}, faccia piatta; angolo parete all'uscita {TH_EXIT:.1f} deg")
print(f"Quote z: fine cilindro {GEO['zB']:.2f}, gola {ZT:.2f}, uscita {ZE:.2f} (altezza totale)")
print(f"Parete sagomata {T_W:.1f} mm = pelle int {T_I} + canale D{D_CH} + pelle est {T_O}")
print(f"Esterno: max D{2*max(r for r,_ in outer):.1f}, flangia D{2*FL_R:.1f} x {FL_T}")
print(f"Max angolo parete dalla verticale: {max_wall:.1f} deg (sbalzo <= 45 ok)")
print(f"Canali: {N} x D{D_CH} goccia, beta {math.degrees(BETA):.0f} deg, z {z_start:.1f}->{z_end:.1f}")
print(f"  rotazione totale {math.degrees(theta):.1f} deg, lunghezza canale {s_len:.1f} mm")
print(f"  max inclinazione canale dalla verticale {max_overhang:.1f} deg")
print(f"  costola minima alla gola {rib_min:.2f} mm")
chk = [dist_to(prof, (r, z)) - D_CH/2 for (_, _, z, r, _) in pts3d]
chk_o = [dist_to(outer_chk, (r, z)) - D_CH/2 for (_, _, z, r, _) in pts3d]
print(f"  pelle interna min {min(chk):.2f} / pelle esterna min {min(chk_o):.2f} mm (cerchio)")
print(f"Volume ~{V/1000:.0f} cm3, massa PETG ~{mass:.0f} g")
for q in (1.5, 2.5, 4.0):
    print(f"  tempo a {q} mm3/s medi: ~{V/q/3600:.0f} h")
print(f"Gas: eps={EPS_CUT:.2f} -> Me={Me:.2f}, pe/p0={pe_p0:.4f}; con p0=4 bar pe={4*pe_p0*1000:.0f} mbar")

os.makedirs(a.out, exist_ok=True)
tag = f"Dt{2*RT:.0f}"
with open(os.path.join(a.out, f"profile_inner_{tag}.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["r_mm", "z_mm"])
    for r, z in prof[::2] + [prof[-1]]: w.writerow([f"{r:.3f}", f"{z:.3f}"])
with open(os.path.join(a.out, f"channel_xyz_{tag}.txt"), "w") as f:
    sel = pts3d[::max(1, len(pts3d)//30)]
    if sel[-1] is not pts3d[-1]:
        sel.append(pts3d[-1])
    for x, y, z, r, th in sel:
        f.write(f"{x:.3f} {y:.3f} {z:.3f}\n")
print(f"CSV scritti in {a.out}")

# ---------------- punti chiave per lo sketch SolidWorks ----------------
print(f"\nAngoli Rao (eps_full={EPS_FULL}, 80 %): theta_n={math.degrees(TH_N):.2f}, theta_e={math.degrees(TH_E):.2f}")
# vertice della conica N -> E (tratto tagliato): incrocio delle tangenti in N e in E
_rN, _zN = GEO['N']; _rE, _zE = prof[-1]
_mN, _mE = math.tan(TH_N), math.tan(math.radians(TH_EXIT))
_zv = (_rE - _rN + _mN*_zN - _mE*_zE) / (_mN - _mE); _rv = _rN + _mN*(_zv - _zN)
print("Punti chiave del profilo interno (r, z) [mm], z=0 faccia iniettore:")
for name, (r, z) in [("A inizio cilindro", (RC, 0)), ("B fine cilindro", (RC, GEO['zB'])),
                     (f"C fine raccordo R{R_FIL:.2f}", GEO['C']), (f"D inizio raccordo R{R_UP:.2f}", GEO['D']),
                     ("T gola", (RT, ZT)), (f"N fine raccordo R{R_DN:.3f}", GEO['N']),
                                          ("Q' vertice conica N->E (rho 0.5)", (_rv, _zv)), ("Q controllo campana completa", GEO['Q']), ("Efull uscita ugello completo", GEO['Efull']),
                     ("M fine camera RS-25 (eps=5)", (RE, Z_MCC)),
                     ("E uscita pezzo (taglio piatto)", prof[-1])]:
    print(f"  {name:40s} r={r:8.3f}  z={z:8.3f}")
print(f"Canale: primo punto z={pts3d[0][2]:.2f} a 0 deg, ultimo punto z={pts3d[-1][2]:.2f} a {math.degrees(pts3d[-1][4]):.1f} deg -> porte a queste quote")
# punto per lo sketch: campana prolungata fino a z = H + 15, poi si taglia a z = H
_rP, _thP = _bez_at_z(H_PART + 15.0)
_mP = math.tan(math.radians(_thP))
_zvP = (_rP - _rN + _mN*_zN - _mP*(H_PART+15)) / (_mN - _mP); _rvP = _rN + _mN*(_zvP - _zN)
print(f"Per lo sketch (faccia piatta): campana N -> E+ ({_rP:.3f}, {H_PART+15:.3f}), angolo {_thP:.2f} deg, vertice conica Q+ ({_rvP:.3f}, {_zvP:.3f}); poi offset e taglio a z={H_PART:.0f}")
# continuita' G1: salto massimo di pendenza tra segmenti consecutivi
jumps = []
for i in range(1, len(prof) - 1):
    a1 = math.atan2(prof[i][0]-prof[i-1][0], prof[i][1]-prof[i-1][1])
    a2 = math.atan2(prof[i+1][0]-prof[i][0], prof[i+1][1]-prof[i][1])
    jumps.append(abs(math.degrees(a2 - a1)))
print(f"Continuita' tangente: salto massimo di pendenza tra punti consecutivi {max(jumps):.2f} deg")
