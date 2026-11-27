import numpy as np
class Scene:
    def __init__(self, filename):
        verts = []
        grani = []
        with open(filename) as file:
            for line in file:
                if line.startswith('v '):
                    s = line.split()
                    verts.append([float(s[1]), float(s[2]), float(s[3])])
                elif line.startswith('f '):
                    s = line.split()
                    grani.append([int(p.split('/')[0]) - 1 for p in s[1:]])
        self.v = np.array(verts, dtype=np.float32)
        self.f = np.array(grani, dtype=np.int32)