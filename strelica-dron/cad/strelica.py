#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
STRELICA - parametarski CAD model brzog FPV drona sa trupom u obliku metka
(polece sa repa, X raspored sa 4 kraka) i lansirne rampe od 2020 Al profila.

    python strelica.py              STL u ../stl, STEP u ../step, izvestaj u ../izvestaj.json
    python strelica.py --check      samo provere (sudari, zazori elisa, stampac, masa)

Sve mere su u milimetrima. Koordinatni sistem drona:
  Z   osa trupa, nos ka +Z (u lebdenju Z gleda nagore)
  +X  "stomak": strana kamere, strelice kontrolera leta i lansirne sine
  Motori su na 45, 135, 225 i 315 stepeni (raspored X).
Koordinatni sistem rampe: X u pravcu lansiranja, Z nagore, tlo je z = 0.

Biblioteka: CadQuery 2.x  (pip install cadquery)
"""
import json
import math
import os
import sys

import cadquery as cq

# ----------------------------------------------------------------------------
# PARAMETRI
# ----------------------------------------------------------------------------
R = 36.0                  # poluprecnik trupa (spoljni precnik 72 mm)
WALL = 1.4                # zid cevi trupa
CLR = 0.25                # radijalni zazor kliznih spojeva
SPIG_RO = R - WALL - CLR  # 34.35 spoljni poluprecnik "cepova" koji ulaze u cevi trupa
SPIG_RI = 32.0            # unutrasnji poluprecnik cepova i glavcine
SPIG_L = 10.0             # duzina preklopa spoja
SCREW_ANG = (0.0, 120.0, 240.0)   # uglovi radijalnih M3 zavrtanja na spojevima

HUB_R = 36.0              # glavcina u ravni sa trupom (bez stepenice u struji)
HUB_Z0, HUB_Z1 = -30.0, 20.0

ARM_ANG = (45.0, 135.0, 225.0, 315.0)   # sva cetiri kraka u ISTOJ ravni (w = 0)
# Nema vise Al cevi: krak je nosac. U glavcini su cetiri radijalna lezista
# ("sockets") u koja ulazi stampani cep (tenon) kraka, pa se zakljucava
# sa dva M3 odozdo u mesingane umetke u cepu.
SOCK_W = 24.0             # visina lezista (duz w = ose trupa)
SOCK_V = 9.4              # sirina lezista (tangencijalno)
SOCK_R0 = 14.0            # unutrasnji kraj lezista
SOCK_CLR = 0.15           # zazor po strani
TEN_BOLT_R = (22.0, 32.0) # dva M3 kroz dno glavcine u cep kraka
SPOKE_V = 10.0            # polu-sirina pune radijalne grede u glavcini
BR_H = SOCK_W / 2 + 2.5   # polu-visina grede

STACK = 30.5              # raspored rupa FC/ESC (30.5 x 30.5 M3)
INS_D = 4.0               # rupa za M3 mesingani umetak (spoljni precnik umetka 4.5-4.6)
INS_L = 6.0               # dubina rupe za umetak

R_MOT = 115.0             # rastojanje ose motora od ose trupa (dijagonala 230 mm)
MOT_PAT = 16.0            # rupe motora 16 x 16 M3 (22xx)
NAC_R = 16.0              # poluprecnik gondole motora
NAC_W0 = -24.0            # motorska ravan gondole (u odnosu na osu cevi)
NAC_W1 = -6.0             # kraj valjka gondole (duza, vitkija kapa napred)
NAC_TIP = 24.0            # vrh kape gondole
SOCK_Z0 = NAC_W0 + 4.0    # -20.0 dno lezista kraka (4 mm police nosi glave M3)
SOCK_Z1 = SOCK_Z0 + SOCK_W
# presek kraka: simetrican profil, raspored debljine NACA 4-cifrenog niza,
# max debljina na 30 % tetive, tetiva lezi duz ose leta (w)
FAIR_C = 42.0             # tetiva preseka kraka
FAIR_T = 13.6             # max debljina
FAIR_TE_T = 1.4           # debljina izlazne ivice (dva zida)
# izlazna ivica lezi TACNO u motorskoj ravni (w = NAC_W0): tako krak stoji
# izlaznom ivicom na podlozi i stampa se bez ijedne podrske
FAIR_LE = FAIR_C + NAC_W0         # 18.0 napadna ivica u lokalnom w
ARM_RIB_T = 1.2           # rebra u kraku
ARM_RIB_N = 7             # broj rebara po kraku
WIRE_V = 3.6              # polu-sirina kanala za kablove motora
WIRE_W = (-21.0, -11.0)   # kanal za kablove (uz izlaznu ivicu)
ROOT_C_K = 1.22           # tetiva u korenu / tetiva (korensko zaobljenje uz trup)
FLARE_T = 19.0            # debljina kraka uz trup
FLARE_U1 = 50.0
WIRE_EXIT_U = (94.0, 100.5)

MOTOR_D, MOTOR_H = 28.0, 19.5     # model motora 2207 (samo za sklop i proveru)
PROP_D = 127.0            # elisa 5 inca
PROP_GAP = 0.5
PROP_T = 7.0

NOSE_Z0 = 95.0            # spoj gornjeg dela trupa i nosa
NOSE_L = 70.0             # duzina ogive
NOSE_WALL = 1.6
DECK_T = 2.0
NOSE_ROOF = 150.0         # vrh unutrasnjeg konusa (45 st.) - stampa bez podrske
CAM_W = 19.0              # "micro" kamera 19 x 19 (za 20 mm kameru stavi 20.0)
CAM_DEPTH = 20.0          # dubina tela kamere (samo za model)
LENS_D = 15.5             # otvor za objektiv
FACET_T = 1.6             # debljina ploce ispred kamere
CAM_X0, CAM_Z0 = 0.0, 100.0       # tacka kroz koju prolazi opticka osa
CAM_TAUS = (25.0, 40.0)   # nagib kamere od ose trupa ka +X (dve varijante nosa)

USB_ANG, USB_Z = 270.0, 38.0      # otvor za USB kontrolera leta (prilagodi svom FC)
VENT_Z = 47.0
ANT_Z = 66.0              # osa unutrasnje antene 5.8 GHz (na -X)
SMA_Z = ANT_Z             # zadrzano ime za budzet otpora (antena je unutra)
ANT_X = -9.0              # pomeraj trolisne antene po X (da ne dira kontroler leta)

LS_Z0 = -145.0            # donji kraj donjeg dela trupa
BAND_H, BAND_W = 14.0, 4.9        # ojacani pojas za bajonet (nosi i lezaj suknje)
SK_SEAT = 32.5                    # upusteni lezaj na dnu trupa: suknja repa lezi u ravni
LUGS = ((90.0, 26.0), (210.0, 26.0), (330.0, 38.0))   # (ugao, sirina) zuba; jedan siri = jedan polozaj
LUG_Z0, LUG_Z1 = -141.5, -137.5
LUG_R = 34.7
TWIST = 25.0              # ugao okretanja repa pri zakljucavanju
G_CLR = 0.25
NOTCH = 1.2               # udubljenje u koje zub "upadne" (blokada)

SK_RO, SK_RI = 36.0, 32.75        # suknja repa (spolja u ravni sa trupom)
TC_Z1 = -131.0
TC_END_Z = -200.0
TC_END_R = 25.0
TC_HOLE_R = 20.0          # izlaz vazduha; kroz isti otvor ide i repna ploca konektora
TC_FUNNEL_Z = -152.0      # levak za bateriju pocinje ispod dna paketa
# stabilizatori na repu (ujedno i stajni trap)
FIN_ANG = (45.0, 135.0, 225.0, 315.0)
FIN_T = 2.6               # debljina ploce stabilizatora
FIN_R_TIP = 70.0          # poluprecnik vrha (raspon 140 mm)
FIN_Z0 = -131.0           # pocetak napadne ivice (na suknji repa)
FIN_Z_KNEE = -184.0       # gde napadna ivica stize do vrha
FIN_Z1 = -209.0           # izlazna ivica (i tacka oslonca pri sletanju)
FIN_R_IN = 24.0           # unutrasnji kraj izlazne ivice

# ---- KRILA (varijanta "Strelica-K": tailsitter sa nosecim krilom) -----------
# U krstarenju trup lezi vodoravno, +Z je napred, nosenje ide ka -X (trbuh +X
# je dole), raspon duz +-Y. Krilo prolazi izmedju diskova elisa: diskovi su
# centrirani na 45 st., pa im je najmanje |x| = 81.3 - 63.5 = 17.8 mm.
WING = True               # False = samo stabilizatori (varijanta "Strelica-Q")

# --- kontroler leta --------------------------------------------------------
# "pixhawk" : Pixhawk 6C Mini na stampanom nosacu; ploca stoji normalno na osu X,
#             strelica gleda u +Z (nos), "dole" ploce u +X (trbuh) -> to je
#             orijentacija za let kao avion, koju ArduPlane trazi kod tailsitter-a.
#             Potrebno za Strelica-K: krilo + QuadPlane (Q_TAILSIT_ENABLE = 1).
# "stack"   : klasican Betaflight/INAV stek 30.5 x 30.5 u XY ravni (Strelica-Q).
FC = "pixhawk" if WING else "stack"
PIX_L, PIX_W, PIX_H = 53.3, 39.0, 16.2    # Pixhawk 6C Mini: duz Z, duz Y, duz X [mm]
PIX_M = 39.2              # masa ploce [g]
PIX_Z0 = 26.0             # donja ivica ploce (strana sa USB/SD gleda u -Z)
PIX_X1 = 19.5             # povrsina nosaca na koju naleze pena ispod ploce
PAD_T = 3.0               # antivibraciona pena ispod kontrolera
SLED_T = 2.6              # debljina ploce nosaca
ESC4 = (30.5, 6.6, 13.0)  # 4-u-1 ESC: strana, debljina sa delovima, masa [g]
ESC_Z0 = 28.0             # donja ivica ESC ploce (ESC stoji na +X strani nosaca)
VTX_Z0 = 62.0             # donja ivica VTX-a na +X strani nosaca
WING_B = 500.0            # ukupan raspon
WING_C = 90.0             # tetiva (pravougaono krilo)
WING_LE = -38.0           # napadna ivica u z drona
WING_T = 0.12             # relativna debljina
WING_CAMB = 0.035         # relativno nadvisenje (ravno dno: stampa bez podrske)
WING_WALL = 1.2
WING_SPAR_XC = 0.20       # ramenjaca na 20 % tetive
WING_SPAR_H = 11.0        # visina kanala ramenjace (duz z)
WING_SPAR_V = 7.0         # debljina ramenjace (duz x)
WING_SPAR_IN = 46.0       # koliko ramenjaca ulazi u trup (preko ose: 2 x 46 > 72)
WING_RIB_N = 9
WING_ROOT = 36.0          # koren krila na povrsini trupa
ELEV_C = 0.26             # dubina elevona (deo tetive)
ELEV_Y = (118.0, 246.0)   # raspon elevona po |y|
ELEV_GAP = 0.6
SERVO = (23.2, 12.2, 22.8)        # SG90/MG90S kutija (duz y, x, z)
SERVO_Y = 104.0           # osa servo kutije po |y|

# ---- ANTENE: sve unutra, nista ne izlazi u struju ---------------------------
GNSS_P = 28.0             # keramicki aktivni patch 28 x 28 x 7.2 (u.FL)
GNSS_P_T = 7.2
GNSS_GND = 42.0           # strana bakarne mase pod patchem (vise ne ulazi u trup fi 72)
GNSS_TILT = 50.0          # nagib lezista od ose trupa ka -X
ANT58_LAM = 51.69         # talasna duzina na 5.8 GHz (mm)
ANT24_LAM = 124.9         # talasna duzina na 2.4 GHz (mm)
ANT_WIRE = 0.8            # zica 0.5 mm2 -> precnik 0.8 mm
JIG_PETALS = 3            # trolisna ("cloverleaf") antena
PCB_ANT = (40.0, 10.0, 1.0)       # flat PCB antena 2.4 GHz sa u.FL
PCB_Z = 54.0              # visina lezista flat antena (iznad cepa glavcine)

# repna ploca sa konektorima (donja strana drona)
PLATE_W = 26.0            # sirina ploce (duz X drona)
PLATE_HALF_L = 22.0       # polu-duzina ploce (duz Y drona)
PLATE_T = 3.0
PLATE_NEST = 2.0          # cep koji ulazi u otvor repa (centriranje)
PLATE_NEST_L = 10.5
PLATE_SCREW_Y = 18.0
XT60_W, XT60_H = 16.4, 8.6        # otvor za ugradni XT60 (XT60E-F / XT60-PB)
XT60_Y = -8.5
XH_W, XH_H = 19.6, 6.8            # otvor za JST-XH 7 pinova (balans 6S; 6S = 7 kontakata)
XH_Y = 9.5
BOSS_R0, BOSS_R1 = 15.0, 20.2     # nosaci ploce sa unutrasnje strane repa
BOSS_HW = 7.0
BOSS_Z1 = -172.0
CAP_T = 2.0               # kapica (zaptivka) za XT60 port

# klizac za klasicnu DIN sinu TS35 (alternativa profilu 2020)
DIN_W = 35.0              # ukupna sirina TS35
DIN_CLR = 0.5
DIN_LIP = 1.0             # debljina flanse sine
DIN_HOOK = 2.6            # koliko kandza ulazi ispod flanse
DIN_JAW = 4.4             # visina kandze
DIN_DEPTH = 7.5           # visina TS35 (za duboku sinu DIN 46277-3 stavi 15.0)

BTN_A_Z, BTN_B_Z = -8.0, -120.0   # klizaci (rail buttons) na +X
RAIL_FACE = 43.0          # rastojanje gornje povrsine sine od ose drona
BTN_FAIR_L = 34.0                 # duzina aerodinamicne stope klizaca
BTN_NECK_D, BTN_NECK_H = 5.8, 2.2
BTN_HEAD_D, BTN_HEAD_H = 10.0, 2.2
BTN_BASE_D = 14.0

BATT = (38.0, 45.0, 78.0)         # model baterije 6S 1300 (X, Y, Z)
BATT_Z0 = -149.0

# rampa
RAIL_LEN = 800.0
BASE_L_LEN, BASE_T_LEN = 600.0, 400.0
PIV_X, PIV_Z = 50.0, 80.0         # osa zgloba (svet)
PIV_OFF = 20.0            # od ose zgloba do donjeg kraja sine
R_LOCK = 40.0
LOCK_ANGLES = (0.0, 45.0, 60.0, 75.0, 90.0)
S_STOP = 85.0             # polozaj granicnika na sini (od donjeg kraja sine)
CHEEK_IN, CHEEK_T = 16.5, 8.0
RAIL_C = RAIL_FACE + 10.0 # osa sine od ose drona

PRINTER = (270.0, 270.0, 256.0)   # QIDI Q2C

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, ".."))


# ----------------------------------------------------------------------------
# POMOCNE FUNKCIJE
# ----------------------------------------------------------------------------
def wp(plane="XY", origin=(0, 0, 0)):
    return cq.Workplane(plane, origin=origin)


def cyl_z(r, z0, z1, x=0.0, y=0.0):
    return wp("XY", (x, y, z0)).circle(r).extrude(z1 - z0)


def ring_z(ro, ri, z0, z1):
    return wp("XY", (0, 0, z0)).circle(ro).circle(ri).extrude(z1 - z0)


def box(x0, x1, y0, y1, z0, z1):
    return wp("XY", ((x0 + x1) / 2, (y0 + y1) / 2, z0)).rect(x1 - x0, y1 - y0).extrude(z1 - z0)


def cyl_y(r, x, z, y0, y1):
    """Valjak duz Y od y0 do y1 (y1 > y0)."""
    return wp("XZ", (x, y1, z)).circle(r).extrude(y1 - y0)


def rot_z(obj, ang):
    return obj.rotate((0, 0, 0), (0, 0, 1), ang)


def radial_cyl(ang, z, d, r0, r1):
    return rot_z(wp("YZ", (r0, 0, z)).circle(d / 2).extrude(r1 - r0), ang)


def radial_box(ang, z, wt, hz, r0, r1):
    return rot_z(wp("YZ", (r0, 0, z)).rect(wt, hz).extrude(r1 - r0), ang)


def swept_cyl(ang, z, d, r0, r1, sweep):
    """Rupa kroz zid, nagnuta unazad za 'sweep' stepeni (antena lezi niz trup)."""
    ln = (r1 - r0) / math.cos(math.radians(sweep)) + 2.0
    c = wp("YZ", (0, 0, 0)).circle(d / 2).extrude(ln)
    c = c.rotate((0, 0, 0), (0, 1, 0), sweep).translate((r0, 0, z))
    return rot_z(c, ang)


def radial_slot(ang, z, length, width, r0, r1, axial=False):
    s = wp("YZ", (r0, 0, z)).slot2D(length, width, 90 if axial else 0).extrude(r1 - r0)
    return rot_z(s, ang)


def revolve_rz(pts, deg=360.0):
    return wp("XZ").polyline(pts).close().revolve(deg, (0, 0, 0), (0, 1, 0))


def sector_rz(pts, a_center, a_width):
    return rot_z(revolve_rz(pts, a_width), a_center - a_width / 2)


def boss_gusset(ang, zc, r_wall, depth, half_w=4.0, half_h=4.0):
    """Ojacanje sa unutrasnje strane zida (za umetak), sa kosinom 45 st. ispod - bez podrske."""
    pts = [(r_wall + 0.5, zc + half_h), (r_wall - depth, zc + half_h),
           (r_wall - depth, zc - half_h), (r_wall + 0.5, zc - half_h - depth - 0.5)]
    return rot_z(wp("XZ").polyline(pts).close().extrude(half_w, both=True), ang)


def ogive_r(z):
    """Spoljni poluprecnik tangentne ogive nosa na visini z."""
    tip = NOSE_Z0 + NOSE_L
    x = tip - z
    if x <= 0:
        return 0.0
    if x >= NOSE_L:
        return R
    rho = (R ** 2 + NOSE_L ** 2) / (2 * R)
    return math.sqrt(max(rho ** 2 - (NOSE_L - x) ** 2, 0.0)) + R - rho


def cone_r(z):
    """Spoljni poluprecnik repa (konus) na visini z."""
    return SK_RO + (TC_END_R - SK_RO) * (LS_Z0 - z) / (LS_Z0 - TC_END_Z)


# ----------------------------------------------------------------------------
# DELOVI DRONA (stampani)
# ----------------------------------------------------------------------------
def hub():
    """Glavcina: cetiri lezista krakova u istoj ravni, FC/ESC stek, oba dela trupa.
    Bez Al cevi - sav moment krakova prenose puna radijalna greda i dva M3."""
    prof = [(SPIG_RI, HUB_Z0 - SPIG_L), (SPIG_RO, HUB_Z0 - SPIG_L), (SPIG_RO, HUB_Z0),
            (HUB_R, HUB_Z0), (HUB_R, HUB_Z1), (SPIG_RO, HUB_Z1), (SPIG_RO, HUB_Z1 + SPIG_L),
            (SPIG_RI, HUB_Z1 + SPIG_L)]
    body = revolve_rz(prof)
    # cetiri pune radijalne grede (nose lezista krakova) + centralni disk
    zb0, zb1 = SOCK_Z0 - 4.0, SOCK_Z1 + 4.0
    zbm = (zb0 + zb1) / 2
    body = body.union(cyl_z(SOCK_R0 + 4.0, zb0, zb1))
    for ang in ARM_ANG:
        body = body.union(radial_box(ang, zbm, 2 * SPOKE_V, zb1 - zb0, 0, HUB_R)
                          .intersect(cyl_z(HUB_R, zb0, zb1)))
    for ang in (0.0, 90.0, 180.0, 270.0):       # rebra izmedju greda (uvijanje)
        body = body.union(radial_box(ang, zbm, 5.0, zb1 - zb0, 0, SPIG_RI))
    # stubici za FC/ESC stek
    for sx in (-1, 1):
        for sy in (-1, 1):
            body = body.union(cyl_z(4.0, zb1 - 0.5, HUB_Z1, sx * STACK / 2, sy * STACK / 2))
    # ojacanja za umetke na cepovima
    for a in SCREW_ANG:
        body = body.union(boss_gusset(a, HUB_Z1 + SPIG_L / 2, SPIG_RI, 4.0))
        body = body.union(rot_z(box(SPIG_RI - 4.0, SPIG_RI + 0.5, -4, 4, HUB_Z0 - SPIG_L,
                                    HUB_Z0 - SPIG_L / 2 + 4), a))
    body = body.union(boss_gusset(0, BTN_A_Z, SPIG_RI, 3.0, 4.5, 4.5))
    # lezista krakova (kablovi motora izlaze kroz suplji cep, pa nema bocnih proreza)
    for ang in ARM_ANG:
        body = body.cut(radial_box(ang, (SOCK_Z0 + SOCK_Z1) / 2,
                                   SOCK_V + 2 * SOCK_CLR, SOCK_W + 2 * SOCK_CLR,
                                   SOCK_R0, HUB_R + 1))
    # dva M3 odozdo u mesingane umetke u cepu kraka
    for ang in ARM_ANG:
        for rb in TEN_BOLT_R:
            body = body.cut(rot_z(cyl_z(1.75, zb0 - 1, zb1 + 1, rb, 0), ang))
            body = body.cut(rot_z(cyl_z(3.3, zb0 - 1, zb0 + 2.4, rb, 0), ang))
    # umetci: stek, spojevi, klizac A
    for sx in (-1, 1):
        for sy in (-1, 1):
            body = body.cut(cyl_z(INS_D / 2, HUB_Z1 - INS_L, HUB_Z1 + 1, sx * STACK / 2, sy * STACK / 2))
    for a in SCREW_ANG:
        for zz in (HUB_Z1 + SPIG_L / 2, HUB_Z0 - SPIG_L / 2):
            body = body.cut(radial_cyl(a, zz, INS_D, SPIG_RO - INS_L, SPIG_RO + 1))
    body = body.cut(radial_cyl(0, BTN_A_Z, INS_D, HUB_R - INS_L, HUB_R + 1))
    return body


def upper_shell():
    """Gornji deo trupa (elektronika)."""
    z0, z1 = HUB_Z1, NOSE_Z0
    s = ring_z(R, R - WALL, z0, z1)
    # nema vise SMA rupe: antena 5.8 GHz je unutra (ASA je prozirna za RF)
    for sgn in (-1, 1):                    # umetci za nosac antene
        s = s.union(boss_gusset(180, ANT_Z + sgn * 10.0, R - WALL, 3.4, 4.5, 4.5))
        s = s.cut(radial_cyl(180, ANT_Z + sgn * 10.0, INS_D, R - INS_L, R + 1))
    for a in (60.0, 300.0):                # ravna lezista za flat PCB antene 2.4 GHz
        s = s.union(radial_box(a, PCB_Z, 14.0, 46.0, R - WALL - 1.6, R - WALL + 0.1))
    for zz in (z0 + SPIG_L / 2, z1 - SPIG_L / 2):
        for a in SCREW_ANG:
            s = s.cut(radial_cyl(a, zz, 3.4, R - WALL - 1, R + 1))
    s = s.cut(radial_slot(USB_ANG, USB_Z, 13, 7, R - WALL - 2, R + 1))
    for a in (30, 330, 150, 210):          # ulaz vazduha na +X, izlaz na -X
        s = s.cut(radial_slot(a, VENT_Z, 16, 3.5, R - WALL - 2, R + 1, axial=True))
    return s


def lower_shell():
    """Donji deo trupa (baterija), sa zubima bajoneta na dnu."""
    z0, z1 = LS_Z0, HUB_Z0
    prof = [(R - BAND_W, z0), (SK_SEAT, z0), (SK_SEAT, TC_Z1), (R, TC_Z1), (R, z1),
            (R - WALL, z1), (R - WALL, z0 + BAND_H),
            (R - BAND_W, z0 + BAND_H - (BAND_W - WALL))]
    s = revolve_rz(prof)
    lug = [(SK_SEAT - 0.3, LUG_Z1), (LUG_R, LUG_Z1), (LUG_R, LUG_Z0),
           (SK_SEAT - 0.3, LUG_Z0 - (LUG_R - SK_SEAT + 0.3))]
    for a, w in LUGS:
        s = s.union(sector_rz(lug, a, w))
    s = s.union(boss_gusset(0, BTN_B_Z, R - WALL, 4.6, 5.0, 5.0))
    if WING:
        # prolaz za ramenjacu krila: ojacan okvir, iznad gornje ivice baterije
        s = s.union(box(SP_X0 - 3.0, SP_X1 + 3.0, -R, R, SP_Z0 - 3.0, SP_Z1 + 3.0)
                    .intersect(ring_z(R - 0.01, R - 4.6, SP_Z0 - 3.5, SP_Z1 + 3.5)))
        s = s.union(ring_z(R - WALL, R - WALL - 1.6, SP_Z0 - 3.0, SP_Z1 + 3.0))
        s = s.cut(box(SP_X0 - 0.2, SP_X1 + 0.2, -R - 1, R + 1, SP_Z0 - 0.2, SP_Z1 + 0.2))
    for a in SCREW_ANG:
        s = s.cut(radial_cyl(a, z1 - SPIG_L / 2, 3.4, R - WALL - 1, R + 1))
    s = s.cut(radial_cyl(0, BTN_B_Z, INS_D, R - INS_L, R + 1))
    return s


def tail_cone():
    """Rep: bajonet (okret 25 st.), levak za bateriju, otvor za izlaz vazduha, lezista nogu."""
    z_f = TC_FUNNEL_Z - (SK_RI - TC_HOLE_R)
    prof = [(SK_RO, TC_Z1), (SK_RO, LS_Z0), (TC_END_R, TC_END_Z), (TC_HOLE_R, TC_END_Z),
            (TC_HOLE_R, z_f), (SK_RI, TC_FUNNEL_Z), (SK_RI, TC_Z1)]
    tc = revolve_rz(prof)
    g0, g1, rg = LUG_Z0 - G_CLR, LUG_Z1 + G_CLR, LUG_R + G_CLR
    ch = rg - SK_RI + 0.1                    # kosina 45 st. na "plafonu" zleba
    sr = SK_SEAT - 0.5
    groove = [(sr, g1), (rg, g1), (rg, g0), (SK_RI - 0.1, g0 - ch), (sr, g0 - ch)]
    entry = [(sr, TC_Z1 + 1), (rg, TC_Z1 + 1), (rg, g0), (SK_RI - 0.1, g0 - ch), (sr, g0 - ch)]
    notch = [(sr, g1 + NOTCH), (rg, g1 + NOTCH), (rg, g1 - 0.5), (sr, g1 - 0.5)]
    for a, w in LUGS:
        ww = w + 3.0
        tc = tc.cut(sector_rz(groove, a + TWIST / 2, ww + TWIST))
        tc = tc.cut(sector_rz(entry, a + TWIST, ww))
        tc = tc.cut(sector_rz(notch, a, w + 2.0))
    for a in FIN_ANG:
        tc = tc.union(rot_z(fin_plate(), a))
    # nosaci repne ploce konektora: kosina 45 st. prema unutra (stampa bez podrske)
    pr = [(BOSS_R1, BOSS_Z1), (BOSS_R1, TC_END_Z), (BOSS_R0, TC_END_Z),
          (BOSS_R0, BOSS_Z1 - (BOSS_R1 - BOSS_R0))]
    for a in (90.0, 270.0):
        tc = tc.union(rot_z(wp("XZ").polyline(pr).close().extrude(BOSS_HW, both=True), a))
    for sy in (-1.0, 1.0):
        tc = tc.cut(cyl_z(INS_D / 2, TC_END_Z - 1, TC_END_Z + INS_L + 0.5, 0, sy * PLATE_SCREW_Y))
    return tc


def connector_plate():
    """Repna ploca na dnu drona: ugradni XT60 (napajanje i punjenje) i JST-XH balans gnezdo.
    Pricvrscuje se sa dva M3 x 10 u umetke u repu; vazduh izlazi pored ploce."""
    z0 = TC_END_Z - PLATE_T
    p = (wp("XY", (0, 0, z0)).rect(PLATE_W, 2 * PLATE_HALF_L).extrude(PLATE_T)
         .edges("|Z").fillet(5.0))
    nest = box(-PLATE_W / 2 + 0.3, PLATE_W / 2 - 0.3, -PLATE_NEST_L, PLATE_NEST_L,
               TC_END_Z - 0.1, TC_END_Z + PLATE_NEST)
    p = p.union(nest.intersect(cyl_z(TC_HOLE_R - 0.35, TC_END_Z - 1, TC_END_Z + PLATE_NEST + 1)))
    for (w, h, yc) in ((XT60_W, XT60_H, XT60_Y), (XH_W, XH_H, XH_Y)):
        p = p.cut(box(-w / 2, w / 2, yc - h / 2, yc + h / 2, z0 - 1, TC_END_Z + PLATE_NEST + 1))
    for sy in (-1.0, 1.0):
        y = sy * PLATE_SCREW_Y
        p = p.cut(cyl_z(1.7, z0 - 1, TC_END_Z + 1, 0, y))
        p = p.cut(cyl_z(3.2, z0 - 0.1, z0 + 1.6, 0, y))      # upust za glavu M3
    return p


def port_cap():
    """Kapica koja zatvara XT60 port kad dron nije na punjenju (TPU ili PETG)."""
    z0 = TC_END_Z - PLATE_T - CAP_T
    c = (wp("XY", (0, 0, z0)).rect(XT60_W + 7, XT60_H + 7).extrude(CAP_T)
         .edges("|Z").fillet(2.5))
    c = c.union(box(-XT60_W / 2 + 0.35, XT60_W / 2 - 0.35, -XT60_H / 2 + 0.35, XT60_H / 2 - 0.35,
                    z0 + CAP_T - 0.1, z0 + CAP_T + 3.0))
    c = c.union(box(-3.0, 3.0, -(XT60_H / 2 + 3.5) - 9.0, -(XT60_H / 2 + 3.5), z0, z0 + 1.2))
    c = c.cut(cyl_z(1.6, z0 - 1, z0 + 2, 0, -(XT60_H / 2 + 3.5) - 6.0))
    return c.translate((0, XT60_Y, 0))


def din_shoe(saddle_r):
    """Klizac za klasicnu DIN sinu TS35: hvata obe flanse sine. Koristi isti M3 umetak
    u trupu kao i klizac za profil 2020, pa dron ide na bilo koju od dve rampe."""
    t0 = RAIL_FACE - saddle_r          # gornja povrsina flansi sine
    hw = DIN_W / 2 + DIN_CLR
    out = hw + 3.2
    b = box(-11.0, 11.0, -out, out, -1.5, t0)
    b = b.cut(wp("XZ", (0, 0, -saddle_r)).circle(saddle_r).extrude(40, both=True))
    for sy in (-1.0, 1.0):
        y0, y1 = sorted((sy * hw, sy * out))
        b = b.union(box(-11.0, 11.0, y0, y1, t0 - 0.1, t0 + DIN_JAW))
        l0, l1 = sorted((sy * (hw - DIN_HOOK), sy * hw))
        b = b.union(box(-11.0, 11.0, l0, l1, t0 + DIN_LIP + 0.4, t0 + DIN_JAW))
    b = b.cut(cyl_z(1.7, -40, 40))
    b = b.cut(cyl_z(3.2, t0 - 2.6, t0 + 0.1))
    return b


def din_stop():
    """Granicnik za DIN rampu: nakaci se na sinu (kao redna stezaljka) i blokira
    samonarezujucim vijkom M3 na dno sine. Jezicak nosi rep drona pre lansiranja.
    Lokalno: X duz sine (ravan dna repa je x = 0), Y bocno, Z od drona ka sini
    (ravan flansi sine je z = 0)."""
    hw = DIN_W / 2 + DIN_CLR
    out = hw + 3.2
    q_top = RAIL_FACE - TC_HOLE_R - 1.0           # 22 mm iznad flansi
    s = box(-9.0, 9.0, -out, out, -4.0, 0.0)      # ploca koja lezi na flansama
    for sy in (-1.0, 1.0):
        y0, y1 = sorted((sy * hw, sy * out))
        s = s.union(box(-9.0, 9.0, y0, y1, -0.1, DIN_JAW))
        l0, l1 = sorted((sy * (hw - DIN_HOOK), sy * hw))
        s = s.union(box(-9.0, 9.0, l0, l1, DIN_LIP + 0.4, DIN_JAW))
    s = s.union(box(-6.0, 0.0, -14.0, 14.0, -q_top, -4.0 + 0.1))        # jezicak
    s = s.union(box(-9.0, 9.0, -8.0, 8.0, -0.1, DIN_DEPTH - 1.5))       # nosac vijka
    s = s.cut(cyl_z(1.3, -5.0, DIN_DEPTH - 1.0))                        # M3 samonarezujuci
    s = s.cut(cyl_z(3.2, -4.1, -2.0))
    return s


def fin_outline():
    """Obris stabilizatora u ravni (r, z); koren prati spoljnu povrsinu repa,
    a zadnji spoljni ugao je oboren - on dodiruje tlo pri sletanju."""
    c = 7.0
    return [(SK_RO, FIN_Z0), (FIN_R_TIP, FIN_Z_KNEE), (FIN_R_TIP, FIN_Z1 + c),
            (FIN_R_TIP - c, FIN_Z1), (FIN_R_IN, FIN_Z1), (TC_END_R - 1.0, TC_END_Z),
            (SK_RO, LS_Z0), (SK_RO, FIN_Z0)]


def fin_area():
    """Povrsina bocne projekcije jednog stabilizatora (mm2) i z njenog tezista."""
    pts = fin_outline()[:-1]
    a2, zc = 0.0, 0.0
    for i in range(len(pts)):
        r0, z0 = pts[i]
        r1, z1 = pts[(i + 1) % len(pts)]
        cr = r0 * z1 - r1 * z0
        a2 += cr
        zc += (z0 + z1) * cr
    return abs(a2) / 2.0, zc / (3.0 * a2)


def fin_plate():
    """Stabilizator: ravna ploca debljine FIN_T koja se stapa sa konusom repa."""
    return wp("XZ").polyline(fin_outline()).close().extrude(FIN_T / 2, both=True)


def naca_yt(xc):
    """Raspored debljine NACA 4-cifrenog niza, normiran (max = 0.1 na 30 % tetive)."""
    return (0.2969 * math.sqrt(xc) - 0.1260 * xc - 0.3516 * xc ** 2
            + 0.2843 * xc ** 3 - 0.1036 * xc ** 4)


# ----------------------------------------------------------------------------
# KRILO (varijanta "Strelica-K")
# ----------------------------------------------------------------------------
Z_SPAR = WING_LE - WING_SPAR_XC * WING_C      # -57 osa ramenjace u z drona
SP_X0, SP_X1 = -WING_SPAR_V - WING_WALL, -WING_WALL
SP_Z0, SP_Z1 = Z_SPAR - WING_SPAR_H / 2, Z_SPAR + WING_SPAR_H / 2
SPAR_Y = 90.0                                 # polu-duzina prolazne ramenjace
WING_Y0 = 26.0                                # krilo zalazi na trup (sedlo)
WING_TIP = WING_B / 2
WING_BOLT_Y = (48.0, 78.0)
HINGE_Z = WING_LE - (1.0 - ELEV_C) * WING_C   # osa obrtanja elevona
HINGE_Y = (ELEV_Y[0] + 6.0, (ELEV_Y[0] + ELEV_Y[1]) / 2, ELEV_Y[1] - 6.0)
HORN_Y = ELEV_Y[0] + 16.0         # rog elevona - izmedju dve usice
BLIS_X = 6.0              # koliko blister (kapak servo lezista) izlazi iz trbuha
COV_T = 1.3               # prirubnica kapka, ulazi u upust u trbuhu krila
SERVO_X0 = -9.2           # unutrasnja strana servo kutije (ostavlja 1.6 mm opne)
COV_Y = (SERVO_Y - 5.0, SERVO_Y + SERVO[0] + 5.0)
COV_HZ = SERVO[2] / 2 + 7.0
COV_RIM = 5.5             # prirubnica kapka oko kupole
COV_SCREW = 3.0           # polozaj dva vijka kapka, od ivice kupole


def wing_section(c=None, n=28, th=None, le=None, x0=0.0):
    """Presek krila (x, z): RAVNO DNO na x = x0 (stampa bez podrske), nadvisena
    gornjaka ka -x. Nosenje u krstarenju ide ka -X, trbuh (+X) je dole."""
    c = WING_C if c is None else c
    th = WING_T * WING_C if th is None else th
    le = WING_LE if le is None else le
    xs = [0.5 * (1.0 - math.cos(math.pi * i / n)) for i in range(n + 1)]
    return [(x0 - 10.0 * th * naca_yt(s), le - s * c) for s in xs]


def wing_half():
    """Polovina krila za +Y (druga je ogledalo). Jedan deo, bez podrske:
    ravno dno lezi na podlozi, gornjaka je kupola najveceg nagiba ~20 st."""
    sec = wing_section()
    tip = wing_section(c=WING_C * 0.88, le=WING_LE - 0.055 * WING_C,
                       th=WING_T * WING_C * 0.50)
    body = (wp("XZ", (0, WING_TIP, 0)).polyline(tip).close()
            .workplane(offset=18.0).polyline(sec).close().loft(ruled=True))
    body = body.union(wp("XZ", (0, WING_TIP - 18.0, 0)).polyline(sec).close()
                      .extrude(WING_TIP - 18.0 - WING_Y0))
    sy, sx, sz = SERVO
    # supljina: dva zida + rebra
    cav = wing_section(c=WING_C - 4 * WING_WALL, le=WING_LE - 2 * WING_WALL,
                       th=WING_T * WING_C - 2 * WING_WALL, x0=-WING_WALL)
    body = body.cut(wp("XZ", (0, WING_TIP - 14.0, 0)).polyline(cav).close()
                    .extrude(WING_TIP - 14.0 - WING_Y0 + 20.0))
    for i in range(WING_RIB_N):
        y = WING_Y0 + 14.0 + i * (WING_TIP - 20.0 - WING_Y0 - 14.0) / max(WING_RIB_N - 1, 1)
        body = body.union(wp("XZ", (0, y + 0.6, 0)).polyline(sec).close().extrude(1.2)
                          .intersect(wp("XZ", (0, WING_TIP, 0)).polyline(sec).close()
                                     .extrude(WING_TIP - WING_Y0)))
    # kanal prolazne ramenjace (do y = SPAR_Y) i vijci kroz ravno dno
    body = body.cut(box(SP_X0 - 0.15, SP_X1 + 0.15, WING_Y0 - 1, SPAR_Y + 0.2,
                        SP_Z0 - 0.15, SP_Z1 + 0.15))
    for yb in WING_BOLT_Y:
        body = body.cut(box(SP_X1 - 0.1, 1, yb - 1.75, yb + 1.75, SP_Z0, SP_Z1))
        body = body.cut(cyl_y(3.2, -0.6, Z_SPAR, -1, yb - 1.9))   # upust glave (sa trbuha)
    # sedlo: koren prati trup
    body = body.cut(cyl_z(R + 0.3, WING_LE - WING_C - 5, WING_LE + 5))
    # leziste servo kutije: prolazni dzep kroz ravno dno, 2.2 mm gornje opne
    body = body.cut(box(SERVO_X0 - 0.4, 0.2, SERVO_Y - 0.5, SERVO_Y + sy + 0.5,
                        Z_SPAR - sz / 2 - 0.5, Z_SPAR + sz / 2 + 0.5))
    body = body.cut(box(SERVO_X0 - 0.4, 0.2, SERVO_Y - 5.4, SERVO_Y + sy + 5.4,
                        Z_SPAR - sz / 2 + 3.6, Z_SPAR - sz / 2 + 6.8))   # flanse kutije
    # upust za prirubnicu kapka (kapak je zaseban deo, pa krilo stampa ravno)
    body = body.cut(box(-COV_T - 0.15, 0.15, COV_Y[0] - COV_RIM - 0.15,
                        COV_Y[1] + COV_RIM + 0.15, Z_SPAR - COV_HZ - COV_RIM - 0.15,
                        Z_SPAR + COV_HZ + COV_RIM + 0.15))
    for yy in (COV_Y[0] - COV_SCREW, COV_Y[1] + COV_SCREW):   # dva M2.5 x 8 samourezna
        body = body.cut(box(-5.4, -1.2, yy - 1.05, yy + 1.05, Z_SPAR - 1.05, Z_SPAR + 1.05))
    body = body.cut(box(-10.0, -1.0, SERVO_Y + sy - 4.0, HORN_Y + 4.0,
                        HINGE_Z - 1.0, Z_SPAR - sz / 2))                 # kanal sipke
    # proreze za elevon
    body = body.cut(box(-40, 1, ELEV_Y[0] - ELEV_GAP, ELEV_Y[1] + ELEV_GAP,
                        WING_LE - WING_C - 1, HINGE_Z))
    for yl in HINGE_Y:
        body = body.union(box(-5.2, -0.8, yl - 3.0, yl + 3.0, HINGE_Z - 5.0, HINGE_Z))
    body = body.cut(cyl_y(1.0, -3.0, HINGE_Z - 2.6, ELEV_Y[0] - 10, ELEV_Y[1] + 10))
    return body


def elevon():
    """Elevon: ploca sa zaobljenom napadnom ivicom i tri usice za osovinu
    od komada filamenta 1.75 mm. Stampa se ravnom stranom na podlozi."""
    c = WING_C * ELEV_C - ELEV_GAP
    z0 = HINGE_Z - ELEV_GAP
    th = 10.0 * WING_T * WING_C * naca_yt(1.0 - ELEV_C) - 0.4
    y0, y1 = ELEV_Y[0], ELEV_Y[1]
    sec = [(0.0, z0)]
    n = 16
    for i in range(n + 1):                      # gornjaka: od debljine u zglobu do ivice
        s = i / n
        sec.append((-th * (1.0 - s) ** 0.72, z0 - s * c))
    e = wp("XZ", (0, y1, 0)).polyline(sec).close().extrude(y1 - y0)
    e = e.union(cyl_y(th / 2, -th / 2, z0 - th / 2, y0, y1))      # zaobljena nap. ivica
    e = e.cut(box(-40, 40, y0 - 1, y1 + 1, z0 + 1, z0 - th / 2))
    for yl in HINGE_Y:                                           # prostor za usice krila
        e = e.cut(box(-6.0, 0.4, yl - 3.0 - ELEV_GAP, yl + 3.0 + ELEV_GAP,
                      z0 - 6.0, z0 + 1))
    for yl in HINGE_Y:                                           # usice elevona
        for sgn in (-1, 1):
            yc = yl + sgn * (3.0 + ELEV_GAP + 1.7)
            e = e.union(box(-4.85, -1.15, yc - 1.6, yc + 1.6, z0 - 4.85, z0))
    e = e.cut(cyl_y(1.05, -3.0, HINGE_Z - 2.6, y0 - 2, y1 + 2))   # ista osa kao u krilu
    e = e.union(box(-9.5, -2.0, HORN_Y - 2.0, HORN_Y + 2.0,
                    z0 - 4.0, z0 - 1.0))                          # rog za potisnu sipku
    e = e.cut(cyl_y(0.8, -8.0, z0 - 2.5, HORN_Y - 3, HORN_Y + 3))
    return e


def wing_spar():
    """Prolazna ramenjaca: jedan stampani nosac kroz trup, oba krila na njemu.
    Stampa se lezeci; opterecenje na savijanje je duz sloja."""
    s = box(SP_X0, SP_X1, -SPAR_Y, SPAR_Y, SP_Z0, SP_Z1)
    for sg in (-1, 1):                 # umetci M3 za oba krila (ulaz sa trbuha)
        for yb in WING_BOLT_Y:
            s = s.cut(box(SP_X1 - INS_L, SP_X1 + 0.1, sg * yb - INS_D / 2,
                          sg * yb + INS_D / 2, Z_SPAR - INS_D / 2, Z_SPAR + INS_D / 2))
    s = s.cut(box(SP_X1 - 1.2, SP_X1 + 0.1, -1.0, 1.0,          # zljeb za kablove servo/elevon
                  SP_Z0 + 1.5, SP_Z1 - 1.5))
    return s


def servo_cover():
    """Kapak servo lezista na trbuhu krila (dva M3 x 8 u umetke u krilu)."""
    sy, sx, sz = SERVO
    y0, y1 = COV_Y
    dome = (wp("XZ", (0, y1, Z_SPAR)).ellipse(BLIS_X, COV_HZ).extrude(y1 - y0)
            .intersect(box(-0.01, BLIS_X + 1, y0, y1, -400, 400)))
    c = dome.cut(wp("XZ", (0, y1 - 1.3, Z_SPAR)).ellipse(BLIS_X - 1.3, COV_HZ - 1.3)
                 .extrude(y1 - y0 - 2.6)
                 .intersect(box(-1, BLIS_X, y0, y1, -400, 400)))
    c = c.union(box(-COV_T, 0.0, y0 - COV_RIM, y1 + COV_RIM,
                    Z_SPAR - COV_HZ - COV_RIM, Z_SPAR + COV_HZ + COV_RIM)
                .cut(box(-COV_T - 1, 1, SERVO_Y - 5.6, SERVO_Y + sy + 5.6,
                         Z_SPAR - sz / 2 - 0.8, Z_SPAR + sz / 2 + 0.8)))
    for yy in (y0 - COV_SCREW, y1 + COV_SCREW):
        c = c.cut(box(-COV_T - 1, BLIS_X + 1, yy - 1.3, yy + 1.3,
                      Z_SPAR - 1.3, Z_SPAR + 1.3))
    return c


def fairing_profile(t=None, c=None, n=32, le=None):
    """Presek kraka (v, w): simetrican profil, max debljina na 30 % tetive.
    v = debljina (duz Y drona), w = duz ose trupa; napadna ivica je na +w."""
    t = FAIR_T if t is None else t
    c = FAIR_C if c is None else c
    le = (NAC_W0 + c) if le is None else le      # izlazna ivica uvek u motorskoj ravni
    xs = [0.5 * (1.0 - math.cos(math.pi * i / n)) for i in range(n + 1)]   # gusce uz ivice
    hf = [5.0 * t * naca_yt(x) + (FAIR_TE_T / 2.0) * x for x in xs]
    pts = [(h, le - x * c) for x, h in zip(xs, hf)]                        # gornja povrsina
    pts += [(-h, le - x * c) for x, h in zip(xs[::-1], hf[::-1])][:-1]     # donja povrsina
    return pts


def nacelle():
    pts = [(0, NAC_W0), (NAC_R, NAC_W0), (NAC_R, NAC_W1)]
    n = 16
    for i in range(1, n):                       # kapa: polu-elipsoid, vitkost ~0.94
        t = (math.pi / 2) * i / n
        pts.append((NAC_R * math.cos(t), NAC_W1 + (NAC_TIP - NAC_W1) * math.sin(t)))
    pts.append((0, NAC_TIP))
    return revolve_rz(pts).translate((R_MOT, 0, 0))


def arm():
    """Krak sa gondolom motora i stampanim cepom koji ulazi u glavcinu.
    Lokalno: u = X (od ose trupa), v = Y, w = Z. Izlazna ivica profila lezi
    u motorskoj ravni (w = NAC_W0), pa krak stoji na njoj i stampa se bez podrske.
    Sva cetiri kraka su ISTI deo i leze u istoj ravni."""
    u_t = 98.0
    # cep (tenon) u glavcinu: pun zid, unutra kanal za kablove
    ten = box(SOCK_R0 + 0.3, HUB_R + 0.2, -SOCK_V / 2, SOCK_V / 2, SOCK_Z0 + SOCK_CLR,
              SOCK_Z1 - SOCK_CLR)
    body = ten.union(wp("YZ", (HUB_R - 0.2, 0, 0)).polyline(fairing_profile()).close()
                     .extrude(u_t - HUB_R + 0.2))
    k_tip = 0.84
    body = body.union(wp("YZ", (u_t, 0, 0)).polyline(fairing_profile()).close()
                      .workplane(offset=R_MOT - u_t)
                      .polyline(fairing_profile(FAIR_T * 0.92, FAIR_C * k_tip,
                                                le=FAIR_LE - FAIR_C * (1 - k_tip))).close()
                      .loft(ruled=True))
    # koren: deblji i duzi presek, pa se prelaz na trup odvija postepeno
    flare = (wp("YZ", (HUB_R - 0.2, 0, 0))
             .polyline(fairing_profile(FLARE_T, FAIR_C * ROOT_C_K,
                                       le=FAIR_LE + FAIR_C * (ROOT_C_K - 1))).close()
             .workplane(offset=FLARE_U1 - HUB_R + 0.2).polyline(fairing_profile()).close()
             .loft(ruled=True))
    body = body.union(flare)
    body = body.union(box(86.0, 105.0, -FAIR_T / 2, FAIR_T / 2, NAC_W0, NAC_W0 + 24.5))
    body = body.union(nacelle())
    body = body.cut(cyl_z(NAC_R + 2.0, NAC_W0 - 200, NAC_W0, R_MOT, 0))
    # supljina: dva zida + rebra; kablovi idu kroz nju i izlaze iz cepa u glavcinu
    cav = (wp("YZ", (SOCK_R0 + 2.4, 0, 0))
           .polyline(fairing_profile(FAIR_T - 2 * WALL, FAIR_C - 2.2 * WALL,
                                     le=FAIR_LE - 1.1 * WALL)).close()
           .extrude(u_t - SOCK_R0 - 2.4))
    cav = cav.intersect(box(SOCK_R0 + 2.4, u_t, -40, 40, SOCK_Z0 + 2.0, FAIR_LE))
    body = body.cut(cav)
    for i in range(ARM_RIB_N):                      # rebra svedu supljinu na kratka polja
        u = HUB_R + 6.0 + i * (u_t - HUB_R - 12.0) / max(ARM_RIB_N - 1, 1)
        body = body.union(box(u - ARM_RIB_T / 2, u + ARM_RIB_T / 2, -20, 20,
                              SOCK_Z0, FAIR_LE).intersect(
            wp("YZ", (SOCK_R0, 0, 0)).polyline(fairing_profile()).close().extrude(u_t)))
    body = body.cut(cyl_z(HUB_R + 0.1, -60, 60).cut(                     # koren prati glavcinu
        box(SOCK_R0 - 1, HUB_R + 1, -SOCK_V / 2, SOCK_V / 2, SOCK_Z0, SOCK_Z1)))
    # kanal za kablove motora uz izlaznu ivicu
    wc = (WIRE_W[0] + WIRE_W[1]) / 2
    body = body.cut(wp("YZ", (SOCK_R0 + 2.4, 0, wc)).rect(2 * WIRE_V, WIRE_W[1] - WIRE_W[0])
                    .extrude(WIRE_EXIT_U[1] - SOCK_R0 - 2.4))
    body = body.cut(box(WIRE_EXIT_U[0], WIRE_EXIT_U[1], -3.5, 3.5, NAC_W0 - 1, WIRE_W[1] - 1))
    for du in (-MOT_PAT / 2, MOT_PAT / 2):
        for dv in (-MOT_PAT / 2, MOT_PAT / 2):
            body = body.cut(cyl_z(1.65, NAC_W0 - 1, NAC_W0 + 4.01, R_MOT + du, dv))
            body = body.cut(cyl_z(3.2, NAC_W0 + 4.0, NAC_TIP + 5, R_MOT + du, dv))
    body = body.cut(cyl_z(4.5, NAC_W0 - 1, NAC_W0 + 5, R_MOT, 0))      # vratilo/osigurac motora
    # dva M3: ulaze odozdo iz glavcine u mesingane umetke u cepu
    for rb in TEN_BOLT_R:
        body = body.cut(cyl_z(INS_D / 2, SOCK_Z0 + SOCK_CLR - 0.5,
                              SOCK_Z0 + SOCK_CLR + INS_L, rb, 0))
    return body


def place_arm(obj, ang):
    return rot_z(obj, ang)


def rail_button(base_t, saddle_r):
    """Klizac za 2020 profil (V-slot / B-tip, prorez 6). Osa = lokalna Z, sedlo prati trup."""
    b = (wp("XY", (0, -(BTN_FAIR_L - BTN_BASE_D) / 2, -1.5))
         .ellipse(BTN_BASE_D / 2, BTN_FAIR_L / 2).extrude(base_t + 1.5))
    b = b.cut(wp("XZ", (0, 0, -saddle_r)).circle(saddle_r).extrude(40, both=True))
    b = b.union(cyl_z(BTN_NECK_D / 2, base_t - 0.1, base_t + BTN_NECK_H))
    top = base_t + BTN_NECK_H + BTN_HEAD_H
    head = cyl_z(BTN_HEAD_D / 2, base_t + BTN_NECK_H, top).faces(">Z").edges().chamfer(0.5)
    b = b.union(head)
    b = b.cut(cyl_z(1.65, -40, 40))
    b = b.cut(cyl_z(3.1, top - 1.8, top + 1))
    return b


def place_button(obj, r_s, z):
    return obj.rotate((0, 0, 0), (1, 1, 1), 120).translate((r_s, 0, z))


def cam_frame(tau):
    t = math.radians(tau)
    d = (math.sin(t), 0.0, math.cos(t))
    e1 = (math.cos(t), 0.0, -math.sin(t))
    return d, e1


def fit_facet(tau):
    """Najdalji polozaj ravni ispred kamere (duz ose kamere) tako da dzep kamere
    sa zidom 1.2 mm stane u ogivu."""
    d, e1 = cam_frame(tau)
    half = CAM_W / 2 + 0.2 + 1.2
    best = None
    for c10 in range(100, 900):
        c = c10 / 10.0
        ok = True
        for s in (c - FACET_T, c - FACET_T - 10, c - FACET_T - 25):
            for a in (-half, half):
                for b in (-half, half):
                    x = CAM_X0 + s * d[0] + a * e1[0]
                    z = CAM_Z0 + s * d[2] + a * e1[2]
                    if math.hypot(x, b) > ogive_r(z) or z < NOSE_Z0 + 2:
                        ok = False
        if ok:
            best = c
    return best


def to_cam(obj, tau):
    return obj.rotate((0, 0, 0), (0, 1, 0), tau).translate((CAM_X0, 0, CAM_Z0))


def nose(tau=25.0):
    """Nos (ogiva) sa kosom plocom za kameru, dzepom kamere i kosim lezistem za GPS."""
    tip = NOSE_Z0 + NOSE_L
    n = 48
    prof = [(0, NOSE_Z0 - SPIG_L), (SPIG_RO, NOSE_Z0 - SPIG_L), (SPIG_RO, NOSE_Z0), (R, NOSE_Z0)]
    for i in range(1, n):
        z = NOSE_Z0 + NOSE_L * i / n
        prof.append((ogive_r(z), z))
    prof.append((0, tip))
    body = revolve_rz(prof)
    # unutrasnja supljina: ogiva umanjena za zid, odozgo zatvorena konusom 45 st.
    z_deck = NOSE_Z0 - SPIG_L + DECK_T
    cav = [(0, z_deck), (SPIG_RI, z_deck), (SPIG_RI, NOSE_Z0)]
    z = NOSE_Z0 + 0.6
    while ogive_r(z) - NOSE_WALL < NOSE_ROOF - z - 0.2:   # unutrasnja ogiva ...
        cav.append((ogive_r(z) - NOSE_WALL, z))
        z += 1.5
    cav.append((0, NOSE_ROOF))                            # ... pa jedan konus 45 st. do vrha
    body = body.cut(revolve_rz(cav))
    # leziste keramickog aktivnog GNSS patcha (28 x 28 x 7.2, u.FL) sa masom
    # ispod: ravan je nagnut GNSS_TILT od ose ka -X, tj. polovi zenit u visenju
    # i zenit u krstarenju. Sve je UNUTRA, nista ne izlazi u struju.
    g, gz = GNSS_GND, 4.0
    cx, cz = -9.0, z_deck + 13.0                  # sredina mase i patcha
    tilt = lambda s: s.rotate((0, 0, 0), (0, 1, 0), -GNSS_TILT).translate((cx, 0, cz))
    sup = tilt(box(-g / 2 - 2, g / 2 + 2, -g / 2 - 2, g / 2 + 2, -gz, 0.0))
    body = body.union(sup.intersect(cyl_z(SPIG_RI - 0.8, z_deck, NOSE_ROOF - 4)))
    body = body.cut(tilt(box(-g / 2, g / 2, -g / 2, g / 2, -2.2, 0.6)))   # dzep za masu
    body = body.cut(cyl_z(4.0, z_deck - DECK_T - 1, cz + 2.0, cx + 15.0, 0))   # u.FL kabl
    body = body.cut(cyl_z(13, z_deck - DECK_T - 1, z_deck + 1, 8, 0))
    # ojacanja i umetci za spoj sa gornjim delom trupa
    for a in SCREW_ANG:
        body = body.union(rot_z(box(SPIG_RI - 4.0, SPIG_RI + 0.5, -4, 4, z_deck - 0.5,
                                    NOSE_Z0 - 1), a))
        body = body.cut(radial_cyl(a, NOSE_Z0 - SPIG_L / 2, INS_D, SPIG_RO - INS_L, SPIG_RO + 1))
    # kamera
    c = fit_facet(tau)
    big = wp("XY", (0, 0, c)).rect(400, 400).extrude(200)
    body = body.cut(to_cam(big, tau))
    pocket = wp("XY", (0, 0, c - FACET_T - 45)).rect(CAM_W + 0.4, CAM_W + 0.4).extrude(45)
    body = body.cut(to_cam(pocket, tau))
    lens = wp("XY", (0, 0, c - FACET_T - 1)).circle(LENS_D / 2).extrude(FACET_T + 2)
    body = body.cut(to_cam(lens, tau))
    zc = c - FACET_T - 7.5
    for y_out in (40.0, -CAM_W / 2):        # prorezi za M2 bocne zavrtnje kamere
        sl = wp("XZ", (0, y_out, zc)).slot2D(9, 2.4, 90).extrude(40 - CAM_W / 2)
        body = body.cut(to_cam(sl, tau))
    return body, c


def ant_jig(lam, petals=JIG_PETALS):
    """Kalup za motanje antene od zice 0.5 mm2 (fi 0.8). Trolisna ("cloverleaf"):
    obim jedne petlje = jedna talasna duzina, pa je precnik trna lam/pi.
    Stampa se bez podrske; kapa trna je 1.2 mm prepust (premosti se)."""
    d = lam / math.pi
    rc = d / (2.0 * math.sin(math.pi / petals)) if petals > 1 else 0.0
    rb = rc + d / 2.0 + 5.0
    z0, zw = 3.0, ANT_WIRE + 0.6
    j = cyl_z(rb, 0, z0)
    for k in range(petals):
        a = math.radians(360.0 * k / petals)
        x, y = rc * math.cos(a), rc * math.sin(a)
        j = j.union(cyl_z(d / 2, z0, z0 + zw, x, y))                   # trn
        j = j.union(cyl_z(d / 2 + 1.2, z0 + zw, z0 + zw + 1.6, x, y))  # kapa drzi zicu
    j = j.cut(cyl_z(2.2, -1, z0 + zw + 3, 0, 0))            # prolaz koaksa (RG178 / u.FL)
    j = j.cut(box(-1.0, 1.0, rc, rb + 1, -1, 1.4))          # ureze: pocetak i kraj zice
    j = j.cut(box(-1.0, 1.0, -rb - 1, -rc, -1, 1.4))
    for k in range(petals):                                  # oznaka: 3 ili 4 tackice
        j = j.cut(cyl_z(1.0, -1, 0.8, rb - 2.5 - 2.6 * k, 0))
    return j


def ant_mount():
    """Nosac trolisne antene UNUTAR gornjeg dela trupa: osa antene je duz X,
    pa nuli gledaju gore i dole, a "krofna" pokriva horizont (i pilota)."""
    ri = R - WALL - 0.15
    m = ring_z(ri, ri - 2.4, ANT_Z - 11.0, ANT_Z + 11.0).intersect(
        box(-R - 1, -13.0, -20.0, 20.0, ANT_Z - 20, ANT_Z + 20))
    m = m.union(box(-ri, -ri + 5.0, -9.0, 9.0, ANT_Z - 6.0, ANT_Z + 6.0)
                .intersect(cyl_z(ri, ANT_Z - 20, ANT_Z + 20)))
    m = m.cut(radial_cyl(180, ANT_Z, 4.4, 0, ri + 1))      # koaks i stablo antene
    for sgn in (-1, 1):                                    # dva M3 kroz nosac u umetke
        m = m.cut(radial_cyl(180, ANT_Z + sgn * 10.0, 3.4, ri - 8, ri + 1))
        m = m.cut(boss_gusset(180, ANT_Z + sgn * 10.0, R - WALL + 0.2, 3.8, 5.4, 5.4))
    return m


# ----------------------------------------------------------------------------
# DELOVI RAMPE (stampani). Lokalni sistem sine: X = s duz sine (0 = donji kraj sine),
# Z = q ka dronu, Y = bocno.
# ----------------------------------------------------------------------------
def ramp_hinge():
    """Zglob sa obrazima: osa M8, blokada M6 na 0 / 45 / 60 / 75 / 90 st. Ujedno spaja profile osnove."""
    xp, zp = PIV_X, PIV_Z
    h = box(-20, 70, -35, 35, 20, 26)
    for sgn in (-1, 1):
        y0, y1 = sorted((sgn * CHEEK_IN, sgn * (CHEEK_IN + CHEEK_T)))
        h = h.union(box(xp - 52, xp + 14, y0, y1, 25.5, zp))
        h = h.union(cyl_y(14, xp, zp, y0, y1))
        h = h.union(cyl_y(9, xp - R_LOCK, zp, y0, y1))
    h = h.cut(cyl_y(4.2, xp, zp, -40, 40))
    for a in LOCK_ANGLES:
        ar = math.radians(a)
        h = h.cut(cyl_y(3.2, xp - R_LOCK * math.cos(ar), zp - R_LOCK * math.sin(ar), -40, 40))
    for (x, y) in ((-10, -25), (-10, 25), (5, 0), (68, 0)):
        h = h.cut(cyl_z(2.7, 19, 27, x, y))
    return h


def ramp_foot():
    """Stopa sine (obuhvata donji kraj sine): rupa zgloba M8 i rupa blokade M6."""
    f = box(-70, 50, -16, 16, -15, 15)
    f = f.cut(box(0, 60, -10.2, 10.2, -10.2, 10.2))
    f = f.cut(cyl_y(4.2, -PIV_OFF, 0, -30, 30))
    f = f.cut(cyl_y(3.2, -PIV_OFF - R_LOCK, 0, -30, 30))
    for sx in (15, 35):
        f = f.cut(cyl_y(2.7, sx, 0, -30, 30))
        f = f.cut(cyl_y(5.0, sx, 0, 13.5, 30))
        f = f.cut(cyl_y(5.0, sx, 0, -30, -13.5))
    return f


def ramp_stop():
    """Granicnik: rep drona se oslanja na jezicak; sedlo se steze M5 u bocne zlebove sine."""
    s1, s0 = S_STOP, S_STOP - 30
    st = box(s0, s1, -16, 16, -10, 16)
    st = st.cut(box(s0 - 1, s1 + 1, -10.2, 10.2, -11, 10.2))
    q_top = RAIL_C - TC_HOLE_R - 1.0
    st = st.union(box(s1 - 14, s1, -8, 8, 15.9, q_top))
    for sx in (s0 + 8, s1 - 8):
        st = st.cut(cyl_y(2.7, sx, 0, -30, 30))
        st = st.cut(cyl_y(5.0, sx, 0, 13.5, 30))
        st = st.cut(cyl_y(5.0, sx, 0, -30, -13.5))
    return st


def ramp_endcap():
    """Kapa na kraju profila osnove, sa usicom za sator-klin."""
    c = box(-15, 3, -13, 13, 0, 23)
    c = c.cut(box(-16, 0, -10.2, 10.2, -1, 20.2))
    c = c.union(box(3, 30, -13, 13, 0, 5))
    c = c.cut(cyl_z(4.5, -1, 6, 18, 0))
    c = c.cut(cyl_z(2.7, 19, 24, -7.5, 0))
    return c


# ----------------------------------------------------------------------------
# KUPOVNI DELOVI (pojednostavljeni modeli, samo za sklop i provere)
# ----------------------------------------------------------------------------
def profile2020(length):
    """Pojednostavljen 2020 profil duz X (0..length), osa u y = z = 0."""
    p = wp("YZ").rect(20, 20).extrude(length)
    p = p.edges("|X").chamfer(1.0)
    for ang in (0, 90, 180, 270):
        slot = box(0, length, -3.1, 3.1, 8.0, 11).union(box(0, length, -5.9, 5.9, 4.6, 8.4))
        p = p.cut(slot.rotate((0, 0, 0), (1, 0, 0), ang))
    for ang in (45, 135, 225, 315):      # dijagonalna rebra drze centralni deo
        p = p.union(box(0, length, -1.2, 1.2, 0, 12).rotate((0, 0, 0), (1, 0, 0), ang))
    p = p.cut(wp("YZ", (-1, 0, 0)).circle(2.1).extrude(length + 2))
    return p


def xt60_panel_model():
    """Ugradni XT60 (XT60E-F) u repnoj ploci - samo za sklop i provere."""
    zf = TC_END_Z - PLATE_T
    m = box(-XT60_W / 2, XT60_W / 2, XT60_Y - XT60_H / 2, XT60_Y + XT60_H / 2, zf - 2.0, zf + 14.0)
    m = m.union(box(-12.5, 12.5, XT60_Y - 7.0, XT60_Y + 7.0, zf - 2.0, zf))
    return m


def xh_socket_model():
    """JST-XH 7 pinova (balans gnezdo za punjenje) u repnoj ploci."""
    zf = TC_END_Z - PLATE_T
    return box(-XH_W / 2, XH_W / 2, XH_Y - XH_H / 2, XH_Y + XH_H / 2, zf - 1.0, zf + 9.0)


def din_rail_model(length):
    """Klasicna DIN sina TS35 duz X, flanse u ravni z = 0, panel na z = DIN_DEPTH."""
    t = 1.0
    w2, c2 = DIN_W / 2, DIN_W / 2 - 5.0
    r = box(0, length, -w2, w2, 0, t)                                  # flanse
    r = r.cut(box(-1, length + 1, -c2, c2, -1, t + 1))
    for sy in (-1.0, 1.0):
        y0, y1 = sorted((sy * c2, sy * (c2 - t)))
        r = r.union(box(0, length, y0, y1, 0, DIN_DEPTH))              # bocni zidovi
        y0, y1 = sorted((sy * c2, sy * w2))
        r = r.union(box(0, length, y0, y1, 0, t))
    r = r.union(box(0, length, -c2, c2, DIN_DEPTH - t, DIN_DEPTH))     # dno (na panelu)
    return r


def servo_model():
    """Servo SG90/MG90S, postavljen u leziste u krilu (+Y strana)."""
    sy, sx, sz = SERVO
    s = box(SERVO_X0, SERVO_X0 + sx, SERVO_Y, SERVO_Y + sy,
            Z_SPAR - sz / 2, Z_SPAR + sz / 2)
    s = s.union(box(SERVO_X0, 0.0, SERVO_Y - 4.6, SERVO_Y + sy + 4.6,
                    Z_SPAR - sz / 2 + 4.0, Z_SPAR - sz / 2 + 6.4))
    return s


def ant_model(lam=ANT58_LAM, petals=JIG_PETALS):
    """Trolisna antena od zice: samo za sklop i proveru (osa duz X)."""
    d = lam / math.pi
    rc = d / 2.0 * math.sin(math.radians(45.0))      # listovi se preklapaju
    a = cyl_z(1.1, -(R - WALL - 2.0) - ANT_X, 0.0)
    for k in range(petals):
        th = 360.0 * k / petals
        loop = ring_z(d / 2 + 0.4, d / 2 - 0.4, -0.4, 0.4)
        loop = loop.rotate((0, 0, 0), (0, 1, 0), 45).translate((rc, 0, 0))
        a = a.union(rot_z(loop, th))
    return a.rotate((0, 0, 0), (0, 1, 0), 90)


def motor_model():
    m = cyl_z(MOTOR_D / 2 - 0.5, -1.5, 0)
    m = m.union(cyl_z(MOTOR_D / 2, -MOTOR_H, -1.5))
    m = m.union(cyl_z(2.5, -MOTOR_H - 12, -MOTOR_H))
    return m


def prop_model():
    p = cyl_z(6.5, -PROP_T, 0)
    for k in range(3):
        bl = wp("XY", (34.5, 0, -PROP_T / 2 - 1)).ellipse(29.0, 6.0).extrude(2.0)
        p = p.union(bl.rotate((0, 0, 0), (0, 0, 1), 120 * k))
    return p


def prop_disc():
    return cyl_z(PROP_D / 2, -PROP_T, 0)


def fc_sled():
    """Nosac kontrolera leta u gornjem delu trupa (stampa se stojeci na stopi).

    Stopa u obliku H se pritegne na ista 4 umetka M3 30.5 x 30.5 u glavcini na
    kojima je stajao stek. Uspravna ploca ima dva lica: na -X je lezaj
    kontrolera (pena + bocni obod), na +X stoje 4-u-1 ESC i VTX, tacno pred
    usisom vazduha na z = 47. Ploca kontrolera tako lezi normalno na osu X,
    tj. u polozaju za let kao avion, kako ArduPlane trazi kod tailsitter-a.
    Ni kontroler ni ESC se ne pritezu kruto: drze ih pena i vezice kroz
    kanale u ploci, jer raspored rupa nije isti na svim izvedbama ploca.
    """
    ri = R - WALL - 0.8                                 # 33.8
    t = SLED_T
    zf0, zf1 = HUB_Z1, HUB_Z1 + 3.0                     # stopa 20 .. 23
    zd1 = PIX_Z0 + PIX_L + 3.0                          # vrh ploce (~82)
    wy = PIX_W / 2.0 + 4.0                              # 23.5
    hs = STACK / 2.0
    ea = ESC4[0] / 2.0

    # stopa: H preko 4 stubica glavcine (ostalo ostaje slobodno za kablove)
    s = None
    for sx in (-1, 1):
        for sy in (-1, 1):
            d = cyl_z(4.6, zf0, zf1, sx * hs, sy * hs)
            s = d if s is None else s.union(d)
    for sy in (-1, 1):
        s = s.union(box(-hs - 4.6, PIX_X1 + t, sy * hs - 3.0, sy * hs + 3.0, zf0, zf1))
    s = s.union(box(hs - 3.0, hs + 3.0, -hs, hs, zf0, zf1))

    # uspravna ploca
    s = s.union(box(PIX_X1, PIX_X1 + t, -wy, wy, zf0, zd1))
    for sy in (-1, 1):                                  # bocni obod lezaja kontrolera
        s = s.union(box(PIX_X1 - PAD_T - 1.0, PIX_X1, sy * (wy - 3.5), sy * (wy - 1.0),
                        zf1, zd1))
    s = s.union(box(PIX_X1 - PAD_T, PIX_X1, -wy, wy, zf1, PIX_Z0))   # donji granicnik

    # lezaj 4-u-1 ESC na +X licu: donja i gornja usna + dva bocna oslonca
    for zz in (ESC_Z0 - 2.0, ESC_Z0 + 2 * ea):
        s = s.union(box(PIX_X1 + t, PIX_X1 + t + 3.0, -ea - 2.0, ea + 2.0, zz, zz + 2.0))
    for sy in (-1, 1):
        s = s.union(box(PIX_X1 + t, PIX_X1 + t + 3.0, sy * (ea + 0.4), sy * (ea + 2.0),
                        ESC_Z0 - 2.0, ESC_Z0 + 2 * ea + 2.0))
    for sy in (-1, 1):                                  # distanceri za VTX
        s = s.union(box(PIX_X1 + t, PIX_X1 + t + 2.0, sy * 6.0, sy * 9.0,
                        VTX_Z0, VTX_Z0 + 20.0))

    # rupe M3 kroz stopu
    for sx in (-1, 1):
        for sy in (-1, 1):
            s = s.cut(cyl_z(1.7, zf0 - 1, zf1 + 1, sx * hs, sy * hs))
    # kanali za vezice (prolaze izvan ivice ploce kontrolera, po oba lica)
    for zz in (ESC_Z0 + 4.0, ESC_Z0 + 2 * ea - 4.0, PIX_Z0 + PIX_L - 6.0):
        for sy in (-1, 1):
            s = s.cut(box(PIX_X1 - 1, PIX_X1 + t + 1, sy * (wy - 3.2), sy * (wy - 0.6),
                          zz - 2.0, zz + 2.0))
    # otvori za vazduh iz usisa na +X
    for k in range(2):
        s = s.cut(radial_cyl(0, ESC_Z0 + 32.0 + 11.0 * k, 9.0, PIX_X1 - 1, PIX_X1 + t + 1))
    # sve staje u cev, a ispod z = 31 i u cep glavcine (unutrasnji r = 32)
    s = s.intersect(cyl_z(31.4, zf0, 31.0).union(cyl_z(ri, 31.0, zd1 + 1)))
    return s


def pixhawk_model():
    """Pixhawk 6C Mini + pena: samo za sklop i proveru."""
    x1 = PIX_X1 - PAD_T
    p = box(x1 - PIX_H, x1, -PIX_W / 2, PIX_W / 2, PIX_Z0, PIX_Z0 + PIX_L)
    p = p.union(box(x1, PIX_X1, -PIX_W / 2 + 4, PIX_W / 2 - 4, PIX_Z0 + 4,
                    PIX_Z0 + PIX_L - 4))
    return p


def esc4_model():
    """4-u-1 ESC uspravno na +X licu nosaca (1 mm pene ispod)."""
    a = ESC4[0] / 2.0
    x0 = PIX_X1 + SLED_T + 1.0
    s = box(x0, x0 + 1.6, -a, a, ESC_Z0, ESC_Z0 + 2 * a)
    return s.union(box(x0 + 1.6, x0 + ESC4[1], -a + 3, a - 3,
                       ESC_Z0 + 3, ESC_Z0 + 2 * a - 3))


def vtx20_model():
    x0 = PIX_X1 + SLED_T + 2.0
    return box(x0, x0 + 6.0, -10.0, 10.0, VTX_Z0, VTX_Z0 + 20.0)


def stack_model():
    s = box(-18, 18, -18, 18, HUB_Z1 + 3, HUB_Z1 + 4.6)              # ESC
    s = s.union(box(-14, 14, -14, 14, HUB_Z1 + 4.6, HUB_Z1 + 9))
    s = s.union(box(-18, 18, -18, 18, HUB_Z1 + 14, HUB_Z1 + 15.6))   # FC
    s = s.union(box(-13, 13, -13, 13, HUB_Z1 + 15.6, HUB_Z1 + 19))
    s = s.union(box(-10, 10, -10, 10, HUB_Z1 + 24, HUB_Z1 + 32))     # VTX
    for sx in (-1, 1):
        for sy in (-1, 1):
            s = s.union(cyl_z(1.5, HUB_Z1, HUB_Z1 + 33, sx * STACK / 2, sy * STACK / 2))
    return s


def battery_model():
    bx, by, bz = BATT
    return box(-bx / 2, bx / 2, -by / 2, by / 2, BATT_Z0, BATT_Z0 + bz)


def camera_model(tau, c):
    body = wp("XY", (0, 0, c - FACET_T - CAM_DEPTH)).rect(CAM_W, CAM_W).extrude(CAM_DEPTH)
    lens = wp("XY", (0, 0, c - FACET_T)).circle(7.0).extrude(FACET_T - 0.3)
    return to_cam(body.union(lens), tau)


def gps_model():
    """Keramicki aktivni GNSS patch 28 x 28 x 7.2 (u.FL) na bakarnoj masi 42 x 42."""
    z_deck = NOSE_Z0 - SPIG_L + DECK_T
    g = GNSS_GND
    m = box(-g / 2, g / 2, -g / 2, g / 2, -2.0, 0.0)
    m = m.union(box(-GNSS_P / 2, GNSS_P / 2, -GNSS_P / 2, GNSS_P / 2, 0.0, GNSS_P_T))
    m = m.rotate((0, 0, 0), (0, 1, 0), -GNSS_TILT)
    return m.translate((-9.0, 0, z_deck + 13.0))


def pcb_ant_model(ang):
    w, h, t = PCB_ANT
    return radial_box(ang, PCB_Z, h, w, R - WALL - 1.6 - t, R - WALL - 1.6)


# ----------------------------------------------------------------------------
# SKLOPOVI
# ----------------------------------------------------------------------------
# stampani delovi: siva ASA (Nature3D "siva"), tamnija nijansa za manje delove
OLIVE = (0.56, 0.57, 0.58)
OLIVE_D = (0.42, 0.43, 0.45)
YELLOW = (0.98, 0.78, 0.05)
BLACK = (0.08, 0.08, 0.08)
ALU = (0.76, 0.77, 0.80)
BLUE = (0.16, 0.32, 0.72)
PCB = (0.10, 0.45, 0.20)
ORANGE = (0.90, 0.40, 0.10)
GREY = (0.25, 0.25, 0.27)


def build_parts():
    """Svi stampani delovi u sopstvenom (modelnom) koordinatnom sistemu."""
    parts = {
        "glavcina": hub(),
        "trup_gornji": upper_shell(),
        "trup_donji": lower_shell(),
        "rep": tail_cone(),
        "krak": arm(),
        "klizac_A": rail_button(RAIL_FACE - HUB_R, HUB_R),
        "klizac_B": rail_button(RAIL_FACE - R, R),
        "ploca_konektora": connector_plate(),
        "kapica_porta": port_cap(),
        "klizac_din_A": din_shoe(HUB_R),
        "klizac_din_B": din_shoe(R),
        "nosac_antene": ant_mount(),
        "nosac_fc": fc_sled() if FC != "stack" else None,
        "kalup_antene_58": ant_jig(ANT58_LAM),
        "kalup_antene_24": ant_jig(ANT24_LAM),
        "rampa_zglob": ramp_hinge(),
        "rampa_stopa": ramp_foot(),
        "rampa_granicnik": ramp_stop(),
        "rampa_granicnik_din": din_stop(),
        "rampa_kapa_profila": ramp_endcap(),
    }
    if parts["nosac_fc"] is None:
        del parts["nosac_fc"]
    if WING:
        parts["krilo"] = wing_half()
        parts["elevon"] = elevon()
        parts["ramenjaca"] = wing_spar()
        parts["kapak_servo"] = servo_cover()
    facets = {}
    for tau in CAM_TAUS:
        n, c = nose(tau)
        parts["nos_kamera%d" % int(tau)] = n
        facets[tau] = c
    return parts, facets


def mirror_y(obj):
    return obj.mirror("XZ")


def drone_items(parts, facets, tau=25.0, with_cots=True):
    """Lista (ime, oblik u sistemu drona, boja, vrsta)."""
    it = [("glavcina", parts["glavcina"], OLIVE_D, "print"),
          ("trup_gornji", parts["trup_gornji"], OLIVE, "print"),
          ("trup_donji", parts["trup_donji"], OLIVE, "print"),
          ("rep", parts["rep"], OLIVE, "print"),
          ("nos", parts["nos_kamera%d" % int(tau)], OLIVE, "print")]
    for a in (45.0, 135.0, 225.0, 315.0):
        it.append(("krak_%d" % a, place_arm(parts["krak"], a), OLIVE, "print"))
    it.append(("klizac_A", place_button(parts["klizac_A"], HUB_R, BTN_A_Z), BLACK, "print"))
    it.append(("klizac_B", place_button(parts["klizac_B"], R, BTN_B_Z), BLACK, "print"))
    it.append(("ploca_konektora", parts["ploca_konektora"], OLIVE_D, "print"))
    it.append(("nosac_antene", parts["nosac_antene"], OLIVE_D, "print"))
    if FC != "stack":
        it.append(("nosac_fc", parts["nosac_fc"], OLIVE_D, "print"))
    if WING:
        for sg, nm in ((1, "L"), (-1, "D")):
            w = parts["krilo"] if sg > 0 else mirror_y(parts["krilo"])
            e = parts["elevon"] if sg > 0 else mirror_y(parts["elevon"])
            k = parts["kapak_servo"] if sg > 0 else mirror_y(parts["kapak_servo"])
            it.append(("krilo_" + nm, w, OLIVE, "print"))
            it.append(("elevon_" + nm, e, OLIVE_D, "print"))
            it.append(("kapak_servo_" + nm, k, OLIVE_D, "print"))
        it.append(("ramenjaca", parts["ramenjaca"], OLIVE_D, "print"))
    if with_cots:
        it.append(("xt60_ugradni", xt60_panel_model(), YELLOW, "cots"))
        it.append(("gnezdo_balans_xh", xh_socket_model(), BLACK, "cots"))
        for a in ARM_ANG:
            zm = NAC_W0
            it.append(("motor_%d" % a, rot_z(motor_model().translate((R_MOT, 0, zm)), a), BLACK, "cots"))
            zp = zm - MOTOR_H - PROP_GAP
            it.append(("elisa_%d" % a, rot_z(prop_model().translate((R_MOT, 0, zp)), a), GREY, "prop"))
        it.append(("baterija", battery_model(), BLUE, "cots"))
        if FC == "stack":
            it.append(("stek", stack_model(), PCB, "cots"))
        else:
            it.append(("pixhawk", pixhawk_model(), PCB, "cots"))
            it.append(("esc_4u1", esc4_model(), PCB, "cots"))
            it.append(("vtx", vtx20_model(), PCB, "cots"))
        it.append(("kamera", camera_model(tau, facets[tau]), BLACK, "cots"))
        it.append(("gnss_patch", gps_model(), BLUE, "cots"))
        it.append(("antena_58", ant_model().translate((ANT_X, 0, ANT_Z)), ORANGE, "cots"))
        for a in (60.0, 300.0):
            it.append(("antena_24_%d" % a, pcb_ant_model(a), PCB, "cots"))
        if WING:
            it.append(("servo_L", servo_model(), BLACK, "cots"))
            it.append(("servo_D", mirror_y(servo_model()), BLACK, "cots"))
    return it


def prop_discs():
    out = []
    for a in ARM_ANG:
        zp = NAC_W0 - MOTOR_H - PROP_GAP
        out.append(("disk_%d" % a, rot_z(prop_disc().translate((R_MOT, 0, zp)), a)))
    return out


def rail_tf(obj, alpha):
    return (obj.translate((PIV_OFF, 0, 0)).rotate((0, 0, 0), (0, 1, 0), -alpha)
            .translate((PIV_X, 0, PIV_Z)))


def drone_on_rail_tf(obj, alpha):
    """Dron na sini: Z drona duz sine, +X drona ka sini, rep na granicniku."""
    beta = 90.0 - alpha
    a = math.radians(alpha)
    s_hat = (math.cos(a), 0.0, math.sin(a))
    q_hat = (-math.sin(a), 0.0, math.cos(a))
    s = S_STOP + PIV_OFF
    p = (PIV_X + s * s_hat[0] + RAIL_C * q_hat[0], 0.0, PIV_Z + s * s_hat[2] + RAIL_C * q_hat[2])
    return (obj.translate((0, 0, -TC_END_Z)).rotate((0, 0, 0), (0, 1, 0), beta)
            .translate(p))


def ramp_items(parts, alpha):
    it = [("sina_2020x800", rail_tf(profile2020(RAIL_LEN), alpha), ALU, "cots"),
          ("rampa_stopa", rail_tf(parts["rampa_stopa"], alpha), ORANGE, "print"),
          ("rampa_granicnik", rail_tf(parts["rampa_granicnik"], alpha), ORANGE, "print"),
          ("rampa_zglob", parts["rampa_zglob"], ORANGE, "print"),
          ("profil_L_2020x600", profile2020(BASE_L_LEN).translate((0, 0, 10)), ALU, "cots"),
          ("profil_T_2020x400", profile2020(BASE_T_LEN).translate((-BASE_T_LEN / 2, 0, 0))
           .rotate((0, 0, 0), (0, 0, 1), 90).translate((-10, 0, 10)), ALU, "cots"),
          ("kapa_L", parts["rampa_kapa_profila"].translate((BASE_L_LEN, 0, 0)), ORANGE, "print"),
          ("kapa_T1", parts["rampa_kapa_profila"].rotate((0, 0, 0), (0, 0, 1), 90)
           .translate((-10, BASE_T_LEN / 2, 0)), ORANGE, "print"),
          ("kapa_T2", parts["rampa_kapa_profila"].rotate((0, 0, 0), (0, 0, 1), -90)
           .translate((-10, -BASE_T_LEN / 2, 0)), ORANGE, "print")]
    return it


# ----------------------------------------------------------------------------
# ORIJENTACIJA ZA STAMPU
# ----------------------------------------------------------------------------
def print_pose(name, shape):
    """Vraca deo okrenut za stampu, centriran, sa dnom na z = 0."""
    s = shape
    if name == "rep":
        s = s.rotate((0, 0, 0), (1, 0, 0), 180)               # suknja na podlozi
    elif name.startswith("klizac_din"):
        s = s.rotate((0, 0, 0), (0, 1, 0), 90)                # na boku: bez podrske
    elif name.startswith("klizac"):
        s = s.rotate((0, 0, 0), (1, 0, 0), 180)               # glava na podlozi
    elif name == "rampa_granicnik_din":
        s = s.rotate((0, 0, 0), (1, 0, 0), 180)               # kandze na podlozi, jezicak nagore
    elif name == "rampa_stopa":
        s = s.rotate((0, 0, 0), (1, 0, 0), 90)                # bok na podlozi
    elif name == "rampa_granicnik":
        s = s.rotate((0, 0, 0), (0, 1, 0), 90)                # sedlo uspravno, jezicak nagore
    bb = s.val().BoundingBox()
    return s.translate((-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, -bb.zmin))


def fits_printer(bb):
    dx, dy, dz = sorted((bb.xlen, bb.ylen))[::-1] + [bb.zlen]
    if dz > PRINTER[2]:
        return False, "visina"
    if dx <= PRINTER[0] and dy <= PRINTER[1]:
        return True, "ravno"
    # pokusaj dijagonalno
    for deg in range(1, 90):
        t = math.radians(deg)
        w = dx * math.cos(t) + dy * math.sin(t)
        h = dx * math.sin(t) + dy * math.cos(t)
        if w <= PRINTER[0] and h <= PRINTER[1]:
            return True, "dijagonalno %d st." % deg
    return False, "ne staje"


# ----------------------------------------------------------------------------
# MASA I TEZISTE
# ----------------------------------------------------------------------------
# gustina g/cm3, ispuna, broj kopija
# ASA (Nature3D siva) za sve delove: gustina 1.07 g/cm3
PRINT_SPEC = {
    "glavcina": ("ASA", 1.07, 0.25, 1),
    "ploca_konektora": ("ASA", 1.07, 0.60, 1),
    "trup_gornji": ("ASA", 1.07, 0.22, 1),
    "trup_donji": ("ASA", 1.07, 0.22, 1),
    "rep": ("ASA", 1.07, 0.20, 1),
    "nos": ("ASA", 1.07, 0.20, 1),
    "krak": ("ASA", 1.07, 0.30, 4),
    "klizac_A": ("ASA", 1.07, 1.00, 1),
    "klizac_B": ("ASA", 1.07, 1.00, 1),
    "nosac_antene": ("ASA", 1.07, 0.40, 1),
    "nosac_fc": ("ASA", 1.07, 0.35, 1),
    "krilo": ("ASA", 1.07, 0.12, 2),
    "elevon": ("ASA", 1.07, 0.30, 2),
    "ramenjaca": ("ASA", 1.07, 1.00, 1),
    "kapak_servo": ("ASA", 1.07, 0.60, 2),
}
SHELL_T = 1.2   # 3 perimetra x 0.4

# kupovni delovi: (masa g, polozaj z u sistemu drona ili None = racuna se)
COTS = ([("FC + ESC stek 30.5 mm", 24.0, HUB_Z1 + 10)] if FC == "stack" else [
    ("Pixhawk 6C Mini", PIX_M, PIX_Z0 + PIX_L / 2),
    ("4-u-1 ESC 45 A (6S)", ESC4[2], ESC_Z0 + ESC4[0] / 2),
    ("naponski modul (power module)", 15.0, -32.0),
    ("pena + vezice za kontroler", 4.0, PIX_Z0 + PIX_L / 2),
]) + [
    ("motori 4 x 2207 (~32 g)", 128.0, None),
    ("elise 4 x 5 inca", 17.0, None),
    ("VTX analogni 20x20", 6.0, (VTX_Z0 + 10.0) if FC != "stack" else HUB_Z1 + 28),
    ("ELRS prijemnik", 1.5, HUB_Z1 + 35),
    ("kondenzator 35 V 1000 uF", 4.0, HUB_Z1 + 8),
    ("XT60 i kablovi 14AWG", 22.0, -15.0),
    ("ugradni XT60 + XH gnezdo + 2 kabla", 14.0, TC_END_Z + 10),
    ("kamera micro analogna", 6.0, None),
    ("GNSS modul (u.FL)", 8.0, NOSE_Z0 + 4),
    ("keramicki aktivni GNSS patch + masa", 14.0, NOSE_Z0 + 12),
    ("antena 5.8 GHz od zice + RG178", 5.0, SMA_Z),
    ("2 x flat PCB antena 2.4 GHz", 3.0, SMA_Z - 26),
    ("zavrtnji, umetci, navrtke", 22.0, -10.0),
    ("baterija 6S 1300 mAh", 210.0, BATT_Z0 + BATT[2] / 2),
    ("pena za bateriju", 4.0, BATT_Z0),
] + ([("2 x servo 9 g + sipke i rogovi", 26.0, Z_SPAR)] if WING else [])


def printed_mass(shape, rho, infill):
    v = shape.val().Volume() / 1000.0             # cm3
    a = shape.val().Area() / 100.0                # cm2
    shell = min(v, a * SHELL_T / 10.0)
    return rho * (shell + infill * max(v - shell, 0.0))


def mass_report(parts, facets, tau=25.0):
    rows, mtot, mz = [], 0.0, 0.0
    for name, shape, _, kind in drone_items(parts, facets, tau, with_cots=False):
        key = name
        for pre in ("krak", "krilo", "elevon", "kapak_servo"):
            if name == pre or name.startswith(pre + "_"):
                key = pre
                break
        mat, rho, inf, _ = PRINT_SPEC[key]
        m = printed_mass(shape, rho, inf)
        z = shape.val().Center().z
        rows.append((name, mat, round(m, 1)))
        mtot += m
        mz += m * z
    m_print = mtot
    zm_mot = NAC_W0 - MOTOR_H / 2
    zp = NAC_W0 - MOTOR_H - PROP_T
    d, e1 = cam_frame(tau)
    zcam = CAM_Z0 + (facets[tau] - 10) * d[2]
    for name, m, z in COTS:
        if z is None:
            z = {"m": zm_mot, "e": zp, "k": zcam}[name[0]]
        rows.append((name, "kupovno", round(m, 1)))
        mtot += m
        mz += m * z
    return rows, m_print, mtot, mz / mtot


# ----------------------------------------------------------------------------
# STABILNOST: procena centra pritiska po bocnoj projekciji (mali napadni uglovi)
# ----------------------------------------------------------------------------
def side_areas(with_fins=True):
    """[(naziv, povrsina mm2, z tezista)] bocne projekcije drona."""
    out = []
    n, a, az = 40, 0.0, 0.0
    for i in range(n):                                   # nos (ogiva)
        z = NOSE_Z0 + NOSE_L * (i + 0.5) / n
        da = 2 * ogive_r(z) * (NOSE_L / n)
        a += da
        az += da * z
    out.append(("nos", a, az / a))
    out.append(("trup", 2 * R * (NOSE_Z0 - LS_Z0), (NOSE_Z0 + LS_Z0) / 2))
    a, az = 0.0, 0.0
    for i in range(n):                                   # konus repa
        z = TC_END_Z + (LS_Z0 - TC_END_Z) * (i + 0.5) / n
        da = 2 * cone_r(z) * ((LS_Z0 - TC_END_Z) / n)
        a += da
        az += da * z
    out.append(("rep", a, az / a))
    # krakovi i gondole: 4 kom pod 45 st. -> projekcija x cos45
    arm = (R_MOT - HUB_R) * FAIR_T + math.pi * NAC_R * NAC_R / 2
    out.append(("krakovi", 4 * arm * math.cos(math.radians(45)), NAC_W0 / 2 + FAIR_LE / 2))
    if WING:
        # krilo lezi u ravni +-Y: u ravni propinjanja radi kao horizontalni
        # stabilizator, pa ulazi SVOJOM TLOCRTNOM povrsinom (Barrowman)
        out.append(("krilo", WING_B * WING_C, WING_LE - 0.42 * WING_C))
    if with_fins:
        fa, fz = fin_area()
        out.append(("stabilizatori", 4 * fa * math.cos(math.radians(45)), fz))
    return out


def cp_report(z_cg):
    rep = {}
    for tag, wf in (("bez_stabilizatora", False), ("sa_stabilizatorima", True)):
        items = side_areas(wf)
        a = sum(x[1] for x in items)
        z = sum(x[1] * x[2] for x in items) / a
        rep[tag] = {"bocna_povrsina_cm2": round(a / 100.0, 1), "centar_pritiska_z_mm": round(z, 1),
                    "rezerva_stabilnosti_mm": round(z_cg - z, 1),
                    "rezerva_kalibara": round((z_cg - z) / (2 * R), 2)}
    rep["napomena"] = ("procena po bocnoj projekciji pri malim napadnim uglovima; "
                       "rezerva > 0 znaci da je centar pritiska iza teziste (ka repu)")
    return rep


# ----------------------------------------------------------------------------
# AERODINAMIKA - budzet otpora (zbir komponenti, Hoerner / Raymer)
# ----------------------------------------------------------------------------
RHO = 1.225               # gustina vazduha, nivo mora
NU = 1.46e-5              # kinematska viskoznost vazduha
V_REF = 45.0              # referentna brzina budzeta (162 km/h)
ALFA_KRST = 15.0          # napadni ugao trupa u brzom horizontalnom letu
SEP_DEG = 12.0            # iznad ovog ugla meridijana strujanje se odvaja od repa
CD_BASE = 0.13            # koeficijent otpora dna (za turbulentan granicni sloj)
CD_STEP = 0.55            # stepenica okrenuta ka struji (puna vrednost, h >> granicni sloj)
CD_CROSS = 0.90           # poprecni otpor vitkog tela (Allen-Perkins, sa korekcijom vitkosti)
ANT_D, ANT_L = 6.0, 55.0  # antena 5.8 GHz: precnik i duzina van trupa
MOT_D = 28.0              # telo motora iza gondole
MOT_CD = 0.20             # motor i glavcina elise u zavetrini gondole
MISC = 0.07               # vijci, procepi, zazori


def cf_turb(re):
    """Trenje ravne ploce, turbulentan sloj (Prandtl-Schlichting)."""
    return 0.455 / (math.log10(max(re, 1.0e5)) ** 2.58)


def ff_strut(toc):
    """Faktor oblika profila (Hoerner): 1 + 2(t/c) + 60(t/c)^4."""
    return 1.0 + 2.0 * toc + 60.0 * toc ** 4


def body_profile(n=160):
    """Spoljni obris trupa od vrha nosa ka dnu repa: niz (z, r), stepenice kao dve tacke."""
    p = []
    tip = NOSE_Z0 + NOSE_L
    for i in range(n + 1):                                   # nos (ogiva)
        z = tip - NOSE_L * i / n
        p.append((z, ogive_r(z)))
    p += [(HUB_Z1, R), (HUB_Z1, HUB_R), (HUB_Z0 + (HUB_R - R), HUB_R), (HUB_Z0, R)]
    p += [(TC_Z1, R), (TC_Z1, SK_RO), (LS_Z0, SK_RO)]        # suknja repa (stepenica)
    m = 40
    for i in range(1, m + 1):                                # konus repa
        p.append((LS_Z0 + (TC_END_Z - LS_Z0) * i / m, cone_r(LS_Z0 + (TC_END_Z - LS_Z0) * i / m)))
    return p


def body_terms(prof, q, v):
    """Trenje + oblik + stepenice + dno, iz obrisa trupa."""
    L = prof[0][0] - prof[-1][0]
    cf = cf_turb(v * (L / 1000.0) / NU)
    step_cda, step_a, segs = 0.0, 0.0, []
    for (z0, r0), (z1, r1) in zip(prof, prof[1:]):
        dz, dr = z0 - z1, r1 - r0
        if dz <= 1e-9:                                         # stepenica okrenuta ka struji
            if dr > 1e-6:
                x = max(prof[0][0] - z0, 1.0)                  # rastojanje od vrha nosa
                dlt = 0.37 * x / max(v * x * 1e-3 / NU, 1.0e4) ** 0.2
                a = math.pi * (r1 ** 2 - r0 ** 2)
                step_cda += CD_STEP * min(1.0, (dr / max(dlt, 0.3)) ** (1.0 / 3.0)) * a
                step_a += a
            continue
        segs.append((z0, r0, z1, r1, math.degrees(math.atan2(-dr, dz))))
    i = len(segs)                                              # zavrsni niz strmiji od praga
    while i > 0 and segs[i - 1][4] > SEP_DEG:
        i -= 1
    odv = i < len(segs)
    th = max(a[4] for a in segs[i:]) if odv else 0.0
    bl = min(max((th - SEP_DEG) / 10.0, 0.0), 1.0)              # 0 = priljubljeno, 1 = odvojeno
    r_end, z_end = prof[-1][1], prof[-1][0]
    r_sep = r_end + bl * ((segs[i][1] if odv else r_end) - r_end)
    z_sep = segs[i][0] if odv and bl > 0.05 else z_end
    swet = sum(math.pi * (a[1] + a[3]) * math.hypot(a[0] - a[2], a[3] - a[1]) for a in segs[:i])
    swet += (1.0 - bl) * sum(math.pi * (a[1] + a[3]) * math.hypot(a[0] - a[2], a[3] - a[1])
                             for a in segs[i:])
    f = L / (2.0 * R)
    ff = 1.0 + 60.0 / f ** 3 + f / 400.0
    d_fric = q * cf * ff * swet * 1e-6
    d_step = q * step_cda * 1e-6
    base_a = max(math.pi * r_sep ** 2 - 295.0, 0.0)            # minus izlaz vazduha za hladjenje
    d_base = q * CD_BASE * base_a * 1e-6
    det = {"duzina_mm": round(L, 1), "vitkost": round(f, 2),
           "okvazena_povrsina_cm2": round(swet / 100, 1),
           "stepenice_cm2": round(step_a / 100, 2), "precnik_dna_mm": round(2 * r_sep, 1),
           "odvajanje_na_z_mm": round(z_sep, 1) if bl > 0.05 else None,
           "ugao_suzenja_repa_deg": round(segs[-1][4], 1)}
    return d_fric, d_step, d_base, det, swet


def section_stats(pts):
    """(tetiva, max debljina, debljina izlazne ivice, obim) iz tacaka preseka (v, w)."""
    ws = [p[1] for p in pts]
    w0, w1 = min(ws), max(ws)
    chord = w1 - w0
    thick = max(p[0] for p in pts) - min(p[0] for p in pts)
    te = [p[0] for p in pts if abs(p[1] - w0) < 1e-6]
    te_t = (max(te) - min(te)) if len(te) > 1 else 0.0
    per = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:] + pts[:1]))
    return chord, thick, te_t, per


def drag_report(v=None, alfa=None):
    """Budzet otpora po komponentama, pri v (m/s) i napadnom uglu trupa alfa (stepeni)."""
    v = V_REF if v is None else v
    alfa = ALFA_KRST if alfa is None else alfa
    q = 0.5 * RHO * v * v
    stavke = []

    prof = body_profile()
    d_fric, d_step, d_base, bdet, _ = body_terms(prof, q, v)
    stavke += [("trup - trenje i oblik", d_fric), ("trup - stepenice", d_step),
               ("trup - dno (baza)", d_base)]

    # krakovi: 4 x nosac profila, raspon od glavcine do gondole
    c, t, te_t, per = section_stats(fairing_profile())
    span = R_MOT - HUB_R - NAC_R
    cf = cf_turb(v * (c / 1000.0) / NU)
    q_int = 1.15 if ROOT_C_K >= 1.20 else 1.30        # korensko zaobljenje smanjuje otpor spoja
    swet_a = per * span
    d_arm = 4 * q * cf * ff_strut(t / c) * swet_a * q_int * 1e-6
    d_arm_b = 4 * q * CD_BASE * (te_t * span) * 1e-6
    stavke += [("krakovi - trenje i oblik", d_arm), ("krakovi - tupa izlazna ivica", d_arm_b)]

    # gondole motora: telo obrtanja duz ose leta
    npts = [(0, NAC_W0), (NAC_R, NAC_W0), (NAC_R, NAC_W1)]
    for i in range(1, 17):
        a = (math.pi / 2) * i / 16
        npts.append((NAC_R * math.cos(a), NAC_W1 + (NAC_TIP - NAC_W1) * math.sin(a)))
    npts.append((0, NAC_TIP))
    swet_n = sum(math.pi * (a[0] + b[0]) * math.hypot(b[0] - a[0], b[1] - a[1])
                 for a, b in zip(npts[1:], npts[2:]))
    ln = NAC_TIP - NAC_W0
    fn = ln / (2 * NAC_R)
    cfn = cf_turb(v * (ln / 1000.0) / NU)
    d_nac = 4 * q * cfn * (1.0 + 0.35 / fn) * swet_n * 1.15 * 1e-6
    nose_f = (NAC_TIP - NAC_W1) / (2 * NAC_R)                 # vitkost kape gondole
    cd_cap = max(0.015, 0.11 - 0.075 * nose_f)                # tupa kapa = otpor pritiska
    d_cap = 4 * q * cd_cap * math.pi * NAC_R ** 2 * 1e-6
    d_nb = 4 * q * CD_BASE * math.pi * (NAC_R ** 2 - (MOT_D / 2) ** 2) * 1e-6
    stavke += [("gondole - trenje i oblik", d_nac), ("gondole - tupa kapa", d_cap),
               ("gondole - dno oko motora", d_nb)]

    # motori i glavcine elisa (isto u obe varijante)
    d_mot = 4 * q * MOT_CD * math.pi * (MOT_D / 2) ** 2 * 1e-6
    stavke.append(("motori i glavcine elisa", d_mot))

    # stabilizatori
    a_fin, _ = fin_area()
    c_fin = (FIN_Z0 - FIN_Z1) * 0.75
    cff = cf_turb(v * (c_fin / 1000.0) / NU)
    d_fin = 4 * q * cff * ff_strut(FIN_T / c_fin) * (2 * a_fin) * 1e-6
    stavke.append(("stabilizatori", d_fin))

    # klizaci za sinu (stalno na trupu)
    h_btn = 3.0 + BTN_NECK_H + BTN_HEAD_H
    cd_btn = 0.40 if BTN_FAIR_L >= 2.0 * BTN_BASE_D else 0.70
    d_btn = 2 * q * cd_btn * (BTN_BASE_D * h_btn) * 1e-6
    stavke.append(("klizaci za sinu", d_btn))

    # antene: sve su unutra (ASA je prozirna za RF) -> nula otpora
    stavke.append(("antene (unutra)", 0.0))

    # krilo (varijanta Strelica-K)
    if WING:
        cw, tw, tew, perw = section_stats(wing_section())
        cfw = cf_turb(v * (cw / 1000.0) / NU)
        swet_w = perw * (WING_B - 2 * WING_ROOT)
        d_w = q * cfw * ff_strut(tw / cw) * swet_w * 1.08 * 1e-6
        d_w += q * CD_BASE * (tew * (WING_B - 2 * WING_ROOT)) * 1e-6
        d_w += 2 * q * 0.055 * (tw * cw) * 1e-6              # otpor spoja krilo/trup
        stavke.append(("krilo - trenje, oblik i spoj", d_w))
        d_sv = 2 * q * 0.35 * (BLIS_X * 2 * COV_HZ) * 1e-6
        stavke.append(("blisteri servo", d_sv))

    f_ax = sum(d for _, d in stavke) * (1.0 + MISC)

    # poprecni otpor pri napadnom uglu (vitko telo): bocna projekcija
    s_side = sum(a for n, a, _ in side_areas(True) if n != "krilo")
    sa = math.radians(alfa)
    d_cross = q * CD_CROSS * s_side * math.sin(sa) ** 3 * 1e-6
    if WING:                              # krilo pri uglu daje indukovani otpor
        ar_w = WING_B / WING_C
        cl = (2 * math.pi / (1 + 2 / ar_w)) * sa
        d_cross += q * (cl * cl / (math.pi * ar_w * 0.85)) * (WING_B * WING_C) * 1e-6
    d_tot = f_ax * math.cos(sa) ** 3 + d_cross

    stavke.sort(key=lambda s: -s[1])
    return {
        "brzina_m_s": v, "brzina_km_h": round(v * 3.6, 1), "napadni_ugao_deg": alfa,
        "trup": bdet,
        "komponente_N": [[k, round(d, 3), round(100 * d / f_ax, 1)] for k, d in stavke],
        "ostalo_N": round(f_ax - sum(d for _, d in stavke), 3),
        "otpor_osni_N": round(f_ax, 2),
        "otpor_poprecni_N": round(d_cross, 2),
        "otpor_ukupno_N": round(d_tot, 2),
        "ekvivalentna_ploca_cm2": round(f_ax / q * 1e4, 2),
        "napomena": ("procena zbirom komponenti pri {:.0f} km/h; osni deo je "
                     "trenje+oblik+baza, poprecni je otpor vitkog tela pri napadnom uglu"
                     .format(v * 3.6)),
    }

# ----------------------------------------------------------------------------
# UCINAK: procena brzine. Dve granice rade jedna protiv druge - raspolozivA
# snaga i korak elise (vrh lopatice ne sme preci ~0.80 Maha).
# ----------------------------------------------------------------------------
PROP_PITCH_IN = 4.8       # korak elise u incima (5 x 4.8)
KV = 2000.0               # Kv motora 2207 na 6S
CELLS = 6
I_MAX = 28.0              # A po motoru, kratkotrajno (ESC 45-50 A; 4 x 28 = 112 A)
U_CELL = 3.55             # napon celije POD opterecenjem (6S 1300 na ~110 A)
ETA_ESC, ETA_MOT, ETA_PROP = 0.95, 0.82, 0.70
E_OSW = 0.85              # Osvaldov faktor krila
A_SOUND = 340.0
TIP_MACH = 0.80
SLIP = 0.85               # elisa ne stize do 100 % brzine koraka dok vuce


def with_wing(flag, fn, *a, **k):
    """Pozovi fn u drugoj konfiguraciji (sa krilom / bez krila)."""
    global WING
    old = WING
    WING = flag
    try:
        return fn(*a, **k)
    finally:
        WING = old


def drag_coeffs():
    """(ekvivalentna ploca osnog otpora m2 na V_REF, bocna povrsina m2)."""
    r = drag_report(V_REF, 0.0)
    f_ax = r["ekvivalentna_ploca_cm2"] * 1e-4
    s_side = sum(a for _, a, _ in side_areas(True)) * 1e-6
    return f_ax, s_side


def perf_report(mass_g, pitch_in=None, kv=None, cells=None, i_max=None,
                prop_d=None):
    """Prva procena ucinka: ravnotezna brzina, domet granica, i sta bi trebalo
    za 300 km/h. Model je prvog reda - ne zamenjuje merenje na stazi."""
    m = mass_g / 1000.0
    w = m * 9.81
    cells = CELLS if cells is None else cells
    i_max = I_MAX if i_max is None else i_max
    kv = KV if kv is None else kv
    pitch = (PROP_PITCH_IN if pitch_in is None else pitch_in) * 25.4e-3
    d_prop = (PROP_D if prop_d is None else prop_d) * 1e-3
    u = cells * U_CELL
    p_shaft = 4.0 * u * i_max * ETA_ESC * ETA_MOT
    f_ax, s_side = drag_coeffs()
    b = WING_B * 1e-3
    s_w = WING_B * WING_C * 1e-6
    ar = WING_B / WING_C
    a_rot = 4.0 * math.pi * (d_prop / 2.0) ** 2

    def f_v(v):                                   # Cf opada sa Re ~ v^-0.18
        return f_ax * (max(v, 5.0) / V_REF) ** -0.18

    def drag_alfa(v):
        """(otpor N, napadni ugao trupa st.). Sa krilom nosi krilo, bez krila
        se trup mora nakloniti pa poprecni otpor eksplodira."""
        q = 0.5 * RHO * v * v
        if WING:
            cl = w / max(q * s_w, 1e-6)
            d = q * f_v(v) + w * w / (q * math.pi * b * b * E_OSW)
            return d, math.degrees(math.asin(min(cl / 5.2, 0.99))), cl
        al = 15.0
        for _ in range(60):
            sa, ca = math.sin(math.radians(al)), math.cos(math.radians(al))
            d = q * f_v(v) * ca ** 3 + q * CD_CROSS * s_side * sa ** 3
            al_n = math.degrees(math.atan2(d, w))
            if abs(al_n - al) < 0.02:
                al = al_n
                break
            al = 0.6 * al + 0.4 * al_n
        sa, ca = math.sin(math.radians(al)), math.cos(math.radians(al))
        return q * f_v(v) * ca ** 3 + q * CD_CROSS * s_side * sa ** 3, al, None

    def p_req(v):
        d, al, _ = drag_alfa(v)
        thrust = math.hypot(w, d) if not WING else math.hypot(d, w / max(1.0, 1e9))
        p = d * v / ETA_PROP
        p += (thrust ** 2) / (2.0 * RHO * a_rot * max(v, 3.0)) / 0.85   # indukovani rotora
        return p, d, al

    def n_tip(v):
        lim = (TIP_MACH * A_SOUND) ** 2 - v * v
        return math.sqrt(max(lim, 0.0)) / (math.pi * d_prop)

    n_el = kv * u * 0.90 / 60.0                   # rev/s pod opterecenjem
    # granica koraka: v = SLIP * n * pitch, n = min(n_el, n_tip(v))
    v_p = 10.0
    for _ in range(200):
        n = min(n_el, n_tip(v_p))
        v_n = SLIP * n * pitch
        if abs(v_n - v_p) < 0.01:
            v_p = v_n
            break
        v_p = 0.5 * v_p + 0.5 * v_n
    # granica snage
    lo, hi = 5.0, 160.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if p_req(mid)[0] < p_shaft:
            lo = mid
        else:
            hi = mid
    v_pow = lo
    v_max = min(v_pow, v_p)
    p300, d300, a300 = p_req(300.0 / 3.6)
    n300 = min(n_el, n_tip(300.0 / 3.6))
    out = {
        "masa_g": round(mass_g, 1),
        "konfiguracija": "sa krilom (Strelica-K)" if WING else "bez krila (Strelica-Q)",
        "snaga_na_vratilima_W": round(p_shaft),
        "obrti_elektricni_rpm": round(n_el * 60),
        "obrti_granica_vrha_rpm": round(n_tip(0.0) * 60),
        "granica_snage_km_h": round(v_pow * 3.6, 1),
        "granica_koraka_km_h": round(v_p * 3.6, 1),
        "procena_max_km_h": round(v_max * 3.6, 1),
        "otpor_na_max_N": round(p_req(v_max)[1], 2),
        "napadni_ugao_na_max_deg": round(p_req(v_max)[2], 1),
        "za_300_km_h": {
            "potreban_otpor_N": round(d300, 2),
            "potrebna_snaga_na_vratilima_W": round(p300),
            "potrebna_snaga_iz_baterije_W": round(p300 / (ETA_ESC * ETA_MOT)),
            "potrebna_struja_6S_A": round(p300 / (ETA_ESC * ETA_MOT) / u, 1),
            "potreban_korak_inca": round(83.333 / (SLIP * n300 * 25.4e-3), 2),
            "obrti_koji_bi_bili_potrebni_rpm": round(83.333 / (SLIP * pitch) * 60),
        },
        "napomena": ("procena prvog reda: osni otpor po budzetu komponenti, "
                     "indukovani po Osvaldu, elisa po koraku i Mahu na vrhu; "
                     "efikasnosti ESC {:.2f} / motor {:.2f} / elisa {:.2f}"
                     .format(ETA_ESC, ETA_MOT, ETA_PROP)),
    }
    if WING:
        q = 0.5 * RHO * v_max * v_max
        cl = w / (q * s_w)
        out["krilo"] = {
            "povrsina_dm2": round(s_w * 100, 2),
            "vitkost": round(ar, 2),
            "opterecenje_g_dm2": round(mass_g / (s_w * 100), 1),
            "cl_na_max": round(cl, 3),
            "brzina_prevlacenja_km_h": round(math.sqrt(2 * w / (RHO * s_w * 1.05)) * 3.6, 1),
        }
        # najbolja finesa: CD0 = f/S, CDi = CL^2/(pi AR e)
        cd0 = f_ax / s_w
        cl_opt = math.sqrt(cd0 * math.pi * ar * E_OSW)
        out["krilo"]["najbolja_finesa"] = round(cl_opt / (2 * cd0), 2)
        out["krilo"]["brzina_najbolje_finese_km_h"] = round(
            math.sqrt(2 * w / (RHO * s_w * cl_opt)) * 3.6, 1)
    return out


def np_report(z_cg, mass_g):
    """Neutralna tacka u krstarenju (krilo + X-rep), po nagibima uzgona."""
    if not WING:
        return {"napomena": "varijanta bez krila: vidi 'stabilnost' (bocna projekcija)"}
    s_w = WING_B * WING_C * 1e-6
    ar_w = WING_B / WING_C
    a_w = 2 * math.pi / (1 + 2 / ar_w)
    z_ac = WING_LE - 0.25 * WING_C
    fa, fz = fin_area()
    s_t = 4 * fa * 1e-6 * math.cos(math.radians(45)) ** 2     # deo u ravni propinjanja
    c_t = (FIN_Z0 - FIN_Z1) * 0.75
    ar_t = (FIN_R_TIP - FIN_R_IN) ** 2 / max(fa, 1.0)
    a_t = 2 * math.pi / (1 + 2 / max(ar_t, 0.6))
    l_t = z_ac - fz
    dz = (a_t / a_w) * (s_t / s_w) * l_t * 0.90
    z_np = z_ac - dz
    return {
        "centar_uzgona_krila_z_mm": round(z_ac, 1),
        "nagib_uzgona_krila_1_rad": round(a_w, 2),
        "povrsina_repa_u_ravni_propinjanja_dm2": round(s_t * 100, 2),
        "krak_repa_mm": round(l_t, 1),
        "neutralna_tacka_z_mm": round(z_np, 1),
        "teziste_z_mm": round(z_cg, 1),
        "rezerva_stabilnosti_mm": round(z_cg - z_np, 1),
        "rezerva_u_procentima_tetive": round(100 * (z_cg - z_np) / WING_C, 1),
        "napomena": ("rezerva 5-15 % tetive je zdrava; rezerva < 0 znaci "
                     "nestabilan avion u krstarenju"),
    }


# ----------------------------------------------------------------------------
# PROVERE
# ----------------------------------------------------------------------------
def vol(shape):
    try:
        return shape.val().Volume()
    except Exception:
        return 0.0


def inter_vol(a, b):
    try:
        return a.intersect(b).val().Volume()
    except Exception:
        return 0.0


def min_dist(a, b):
    return a.val().distance(b.val())


def run_checks(parts, facets):
    rep = {"sudari_dron": [], "zazor_elisa_mm": {}, "rampa": {}, "stampac": {}}
    items = drone_items(parts, facets, 25.0, with_cots=True)
    solids = [(n, s) for (n, s, _, k) in items if k != "prop"]
    # sudari delova drona (zapremina preseka > 1 mm3)
    for i in range(len(solids)):
        for j in range(i + 1, len(solids)):
            ni, si = solids[i]
            nj, sj = solids[j]
            bi, bj = si.val().BoundingBox(), sj.val().BoundingBox()
            if (bi.xmax < bj.xmin or bj.xmax < bi.xmin or bi.ymax < bj.ymin or bj.ymax < bi.ymin
                    or bi.zmax < bj.zmin or bj.zmax < bi.zmin):
                continue
            v = inter_vol(si, sj)
            if v > 1.0:
                rep["sudari_dron"].append((ni, nj, round(v, 1)))
    rep["dodiri"] = []   # klizne povrsine: poklopljene ravni daju zanemarljiv presek
    # zazor elisa prema svim delovima drona
    for dn, disc in prop_discs():
        dmin = min(min_dist(disc, s) for (n, s) in solids if not n.startswith("motor"))
        rep["zazor_elisa_mm"][dn] = round(dmin, 1)
    # rampa: elise i dron prema rampi, najniza tacka elisa
    for alpha in (45.0, 60.0, 75.0, 90.0):
        r_items = ramp_items(parts, alpha)
        r_solids = [(n, s) for (n, s, _, k) in r_items]
        dron = [(n, drone_on_rail_tf(s, alpha)) for (n, s) in solids]
        discs = [(n, drone_on_rail_tf(s, alpha)) for (n, s) in prop_discs()]
        zmin = min(s.val().BoundingBox().zmin for (n, s) in discs)
        dprop = min(min_dist(d, s) for (_, d) in discs for (_, s) in r_solids)
        coll = []
        for (n1, s1) in dron:
            for (n2, s2) in r_solids:
                v = inter_vol(s1, s2)
                if v <= 1.0:
                    continue
                if n1.startswith("klizac") and n2.startswith("sina"):
                    rep["dodiri"].append((int(alpha), n1, n2, round(v, 1)))
                else:
                    coll.append((n1, n2, round(v, 1)))
        rep["rampa"][int(alpha)] = {"elise_iznad_tla_mm": round(zmin, 1),
                                    "zazor_elisa_rampa_mm": round(dprop, 1),
                                    "sudari": coll}
    for name, shape in parts.items():
        bb = print_pose(name, shape).val().BoundingBox()
        ok, how = fits_printer(bb)
        rep["stampac"][name] = {"mere_mm": [round(bb.xlen, 1), round(bb.ylen, 1), round(bb.zlen, 1)],
                                "staje": ok, "nacin": how}
    return rep


# ----------------------------------------------------------------------------
# IZVOZ
# ----------------------------------------------------------------------------
def export_all(parts, facets):
    os.makedirs(os.path.join(OUT, "stl"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "step"), exist_ok=True)
    for name, shape in parts.items():
        posed = print_pose(name, shape)
        cq.exporters.export(posed, os.path.join(OUT, "stl", name + ".stl"),
                            tolerance=0.03, angularTolerance=0.1)
        cq.exporters.export(posed, os.path.join(OUT, "step", name + ".step"))
    # sklopovi
    for tag, items in (("sklop_dron", drone_items(parts, facets, 25.0)),
                       ("sklop_rampa_60", ramp_items(parts, 60.0)
                        + [(n, drone_on_rail_tf(s, 60.0), c, k)
                           for (n, s, c, k) in drone_items(parts, facets, 25.0)])):
        assy = cq.Assembly(name=tag)
        for (n, s, c, k) in items:
            assy.add(s, name=n, color=cq.Color(*c))
        assy.save(os.path.join(OUT, "step", tag + ".step"))


def export_glb(parts, facets, outdir):
    os.makedirs(outdir, exist_ok=True)
    scenes = {
        "dron": drone_items(parts, facets, 25.0),
        "rampa60": ramp_items(parts, 60.0) + [(n, drone_on_rail_tf(s, 60.0), c, k)
                                              for (n, s, c, k) in drone_items(parts, facets, 25.0)],
        "rampa90": ramp_items(parts, 90.0) + [(n, drone_on_rail_tf(s, 90.0), c, k)
                                              for (n, s, c, k) in drone_items(parts, facets, 25.0)],
    }
    for tag, items in scenes.items():
        assy = cq.Assembly(name=tag)
        for (n, s, c, k) in items:
            assy.add(s, name=n, color=cq.Color(*c))
        assy.save(os.path.join(outdir, tag + ".glb"), tolerance=0.08, angularTolerance=0.15)


def main():
    parts, facets = build_parts()
    rows, m_print, m_tot, z_cg = mass_report(parts, facets)
    report = {"masa_stampano_g": round(m_print, 1), "masa_ukupno_g": round(m_tot, 1),
              "teziste_z_mm": round(z_cg, 1), "stavke": rows,
              "ravan_kamere_c_mm": {str(k): v for k, v in facets.items()}}
    report["stabilnost"] = cp_report(z_cg)
    report["neutralna_tacka"] = np_report(z_cg, m_tot)
    report["ucinak"] = perf_report(m_tot)
    report["ucinak_5x6.5"] = perf_report(m_tot, pitch_in=6.5)
    report["aerodinamika"] = {"osno_0_deg": drag_report(V_REF, 0.0),
                              "manevar_8_deg": drag_report(V_REF, 8.0)}
    if WING:
        report["aerodinamika"]["uporedjenje_162_km_h"] = {
            "sa_krilom_N": drag_report(V_REF, 1.0)["otpor_ukupno_N"],
            "bez_krila_N": with_wing(False, drag_report, V_REF, 30.0)["otpor_ukupno_N"],
            "napomena": ("bez krila trup mora da se nakloni ~30 st. da bi nosio, "
                         "pa poprecni otpor nosi vecinu; sa krilom trup leti na ~1 st."),
        }
        report["ucinak_bez_krila"] = with_wing(False, perf_report, m_tot - 175.0)
    report.update(run_checks(parts, facets))
    if "--check" not in sys.argv:
        export_all(parts, facets)
    if "--glb" in sys.argv:
        export_glb(parts, facets, sys.argv[sys.argv.index("--glb") + 1])
    with open(os.path.join(OUT, "izvestaj.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in report.items() if k != "stavke"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
