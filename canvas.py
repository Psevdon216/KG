import math
from numba import njit
@njit(cache=True)
def baricentr(x, y, x0, y0, x1, y1, x2, y2):
    znam = (x0 - x2) * (y1 - y2) - (x1 - x2) * (y0 - y2)
    w0 = ((x - x2) * (y1 - y2) - (x1 - x2) * (y - y2)) / znam
    w1 = ((x0 - x2) * (y - y2) - (x - x2) * (y0 - y2)) / znam
    return w0, w1, 1 - w0 - w1
@njit(cache=True)
def draw_tri_z(img, zbuf, px0, py0, z0, px1, py1, z1, px2, py2, z2, r, g, b):
    h, w = img.shape[:2]
    min_x = max(0, int(min(min(px0, px1), px2)))
    max_x = min(w - 1, int(max(max(px0, px1), px2)))
    min_y = max(0, int(min(min(py0, py1), py2)))
    max_y = min(h - 1, int(max(max(py0, py1), py2)))
    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            w0, w1, w2 = baricentr(x + 0.5, y + 0.5, px0, py0, px1, py1, px2, py2)
            if w0 >= 0 and w1 >= 0 and w2 >= 0:
                z_val = w0 * z0 + w1 * z1 + w2 * z2
                if z_val < zbuf[y, x]:
                    zbuf[y, x] = z_val
                    img[y, x, 0] = r
                    img[y, x, 1] = g
                    img[y, x, 2] = b
@njit(cache=True)
def render_(img, zbuf, verts, grani, lx, ly, lz, a, perspective):
    h, w = img.shape[:2]
    cx = w / 2
    cy = h / 2
    for k in range(len(grani)):
        i0, i1, i2 = grani[k, 0], grani[k, 1], grani[k, 2]
        x0, y0, z0 = verts[i0, 0], verts[i0, 1], verts[i0, 2]
        x1, y1, z1 = verts[i1, 0], verts[i1, 1], verts[i1, 2]
        x2, y2, z2 = verts[i2, 0], verts[i2, 1], verts[i2, 2]
        ux, uy, uz = x1 - x2, y1 - y2, z1 - z2
        vx, vy, vz = x1 - x0, y1 - y0, z1 - z0
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        l = math.sqrt(nx * nx + ny * ny + nz * nz)
        nx /= l
        ny /= l
        nz /= l
        cosa = nx * lx + ny * ly + nz * lz
        if cosa >= 0:
            continue
        r = int(-255 * cosa)
        if perspective:
            px0 = a * x0 / z0 + cx
            py0 = (h - 1) - (a * y0 / z0 + cy)
            px1 = a * x1 / z1 + cx
            py1 = (h - 1) - (a * y1 / z1 + cy)
            px2 = a * x2 / z2 + cx
            py2 = (h - 1) - (a * y2 / z2 + cy)
        else:
            px0 = a * x0 + cx
            py0 = (h - 1) - (a * y0 + cy)
            px1 = a * x1 + cx
            py1 = (h - 1) - (a * y1 + cy)
            px2 = a * x2 + cx
            py2 = (h - 1) - (a * y2 + cy)
        draw_tri_z(img, zbuf, px0, py0, z0, px1, py1, z1, px2, py2, z2, r, 0, 0)