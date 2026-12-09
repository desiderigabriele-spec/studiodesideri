# Stima di quanto il filmato generato è spostato/ingrandito rispetto al nostro (trasformazione affine, metodo ECC di OpenCV).
import numpy as np, cv2, sys
def stima(a, b, maschera=None, s=0.5):
    A = cv2.imread(a, 0).astype(np.float32) / 255; B = cv2.imread(b, 0).astype(np.float32) / 255
    A2 = cv2.resize(A, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); B2 = cv2.resize(B, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    W = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 300, 1e-7)
    m = None
    if maschera is not None:
        m = np.zeros(A2.shape, np.uint8); x0, y0, x1, y1 = [int(v * s) for v in maschera]; m[y0:y1, x0:x1] = 255
    cc, W = cv2.findTransformECC(B2, A2, W, cv2.MOTION_AFFINE, crit, m, 5)
    W[:, 2] /= s
    return cc, W
if __name__ == '__main__':
    for a, b, mk in (('g0.png', 'mez0-o.png', (0, 0, 1920, 560)), ('g105.png', 'mez27-o.png', None), ('g100.png', 'mez27-o.png', None)):
        cc, W = stima(a, b, mk); print(a, b, round(cc, 4)); print(W.round(4))
