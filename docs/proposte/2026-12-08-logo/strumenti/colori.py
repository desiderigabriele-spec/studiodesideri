# Differenza tra colori: CIEDE2000 (Sharma, Wu, Dalal 2005, "The CIEDE2000 color-difference formula").
import math
def _lab(h):
    h = h.lstrip('#'); rgb = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    rgb = [((c + .055) / 1.055) ** 2.4 if c > .04045 else c / 12.92 for c in rgb]
    r, g, b = rgb
    X = (r*.4124 + g*.3576 + b*.1805) / .95047; Y = r*.2126 + g*.7152 + b*.0722; Z = (r*.0193 + g*.1192 + b*.9505) / 1.08883
    f = lambda t: t ** (1/3) if t > .008856 else 7.787 * t + 16/116
    return 116*f(Y) - 16, 500*(f(X) - f(Y)), 200*(f(Y) - f(Z))
def de2000(c1, c2):
    L1, a1, b1 = _lab(c1); L2, a2, b2 = _lab(c2)
    C1 = math.hypot(a1, b1); C2 = math.hypot(a2, b2); Cm = (C1 + C2) / 2
    G = .5 * (1 - math.sqrt(Cm**7 / (Cm**7 + 25**7)))
    a1p, a2p = a1*(1+G), a2*(1+G); C1p, C2p = math.hypot(a1p, b1), math.hypot(a2p, b2)
    h1p = math.degrees(math.atan2(b1, a1p)) % 360; h2p = math.degrees(math.atan2(b2, a2p)) % 360
    dLp = L2 - L1; dCp = C2p - C1p
    dh = h2p - h1p
    if C1p*C2p == 0: dh = 0
    elif dh > 180: dh -= 360
    elif dh < -180: dh += 360
    dHp = 2 * math.sqrt(C1p*C2p) * math.sin(math.radians(dh / 2))
    Lm = (L1 + L2) / 2; Cmp = (C1p + C2p) / 2
    if C1p*C2p == 0: hm = h1p + h2p
    elif abs(h1p - h2p) <= 180: hm = (h1p + h2p) / 2
    else: hm = (h1p + h2p + 360) / 2 if h1p + h2p < 360 else (h1p + h2p - 360) / 2
    Tt = 1 - .17*math.cos(math.radians(hm-30)) + .24*math.cos(math.radians(2*hm)) + .32*math.cos(math.radians(3*hm+6)) - .2*math.cos(math.radians(4*hm-63))
    dth = 30 * math.exp(-((hm - 275) / 25) ** 2); Rc = 2 * math.sqrt(Cmp**7 / (Cmp**7 + 25**7))
    SL = 1 + .015*(Lm-50)**2 / math.sqrt(20 + (Lm-50)**2); SC = 1 + .045*Cmp; SH = 1 + .015*Cmp*Tt
    RT = -math.sin(math.radians(2*dth)) * Rc
    return math.sqrt((dLp/SL)**2 + (dCp/SC)**2 + (dHp/SH)**2 + RT*(dCp/SC)*(dHp/SH))
