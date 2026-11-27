import math
import numpy as np
from canvas import render_
WIDTH = 1000
HEIGHT = 1000
INIT_TX = 0.0
INIT_TY = -0.1
INIT_TZ = 0.5
A_PARALLEL = 5000
A_PERSPECTIVE = 2500
class Renderer:
    def __init__(self, w=WIDTH, h=HEIGHT):
        self.w = w
        self.h = h
        self.img = np.zeros((h, w, 3), dtype=np.uint8)
        self.zbuf = np.full((h, w), np.inf, dtype=np.float32)
        self.svet = [0, 0, 1]
        self.alpha = 0.0
        self.beta = 0.0
        self.gamma = 0.0
        self.tx = INIT_TX
        self.ty = INIT_TY
        self.tz = INIT_TZ
        self.perspective = True
    def render(self, scene):
        self.img.fill(0)
        self.zbuf.fill(np.inf)
        ca, sa = math.cos(self.alpha), math.sin(self.alpha)
        cb, sb = math.cos(self.beta), math.sin(self.beta)
        cg, sg = math.cos(self.gamma), math.sin(self.gamma)
        rx = np.array([[1, 0, 0], [0, ca, sa], [0, -sa, ca]], dtype=np.float32)
        ry = np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]], dtype=np.float32)
        rz = np.array([[cg, sg, 0], [-sg, cg, 0], [0, 0, 1]], dtype=np.float32)
        r = rx @ ry @ rz
        verts = scene.v @ r.T + np.array([self.tx, self.ty, self.tz], dtype=np.float32)
        if self.perspective:
            a = A_PERSPECTIVE
        else:
            a = A_PARALLEL
        render_(self.img, self.zbuf, verts, scene.f, self.svet[0], self.svet[1], self.svet[2], a, self.perspective)
        return self.img