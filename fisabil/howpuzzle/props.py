"""Shared props for line-6 episodes (week 1 on): animals, boat, river banks, machines, buildings.
Everything faces -y like kit3d.Bean/Camel and is built from kit3d primitives, one solid = one object where seams
would show (see RULES.md: Workbench outlines every object)."""
import math
import random

import kit3d as K

K.PAL.update({
    "water": (0.16, 0.58, 0.92), "water_d": (0.08, 0.38, 0.75), "grass": (0.42, 0.82, 0.30), "grass_d": (0.30, 0.66, 0.24),
    "wolf": (0.55, 0.57, 0.66), "wolf_d": (0.36, 0.37, 0.45), "wool": (0.98, 0.97, 0.93), "hay": (0.55, 0.85, 0.25),
    "chalk": (0.93, 0.88, 0.74), "clayrock": (0.62, 0.50, 0.42), "seabed": (0.48, 0.42, 0.40), "glassb": (0.55, 0.78, 0.95),
    "metal": (0.75, 0.78, 0.82), "uk": (0.80, 0.12, 0.20), "fr": (0.15, 0.35, 0.85), "laser": (1.0, 0.15, 0.25),
    "limestone": (0.92, 0.84, 0.66), "granite": (0.80, 0.45, 0.42), "mud": (0.50, 0.36, 0.24), "coin": (1.0, 0.80, 0.20),
    "coin_d": (0.85, 0.60, 0.10), "cell": (0.55, 0.55, 0.62), "lion": (0.95, 0.65, 0.20), "mane": (0.75, 0.35, 0.10),
})


# ---------------- animals ----------------
class Quad:
    """Cartoon four-legged animal facing -y. kind: wolf | sheep | lion. .walk(t, speed), .jaw(u) opens the mouth."""

    def __init__(self, name, kind="wolf", loc=(0, 0, 0), rot=0.0, s=1.0, parent=None):
        self.kind = kind
        self.root = K.empty(name, loc, parent, rot=(0, 0, rot), scale=s)
        self.body = K.empty(name + "_bd", (0, 0, 0), self.root)
        col, dk = {"wolf": ("wolf", "wolf_d"), "sheep": ("wool", "black"), "lion": ("lion", "mane")}[kind]
        leg_col = "black" if kind == "sheep" else dk
        if kind == "sheep":
            for k, (x, y, z, r) in enumerate(((0, 0, 1.0, 0.62), (0.28, -0.35, 1.05, 0.42), (-0.28, -0.35, 1.05, 0.42),
                                              (0.28, 0.38, 1.02, 0.42), (-0.28, 0.38, 1.02, 0.42), (0, 0, 1.38, 0.42),
                                              (0, -0.5, 1.25, 0.36), (0, 0.55, 1.2, 0.36))):
                K.sphere(name + "_wool%d" % k, (x, y, z), r, col, parent=self.body, seg=14, rings=8)
        else:
            K.sphere(name + "_torso", (0, 0, 1.05), 0.6, col, parent=self.body, scale=(0.75, 1.45, 0.72), seg=20, rings=12)
        self.neck = K.empty(name + "_nk", (0, -0.75, 1.3), self.body)
        self.head = K.empty(name + "_hd", (0, -0.2, 0.25), self.neck)
        hc = "black" if kind == "sheep" else col
        K.sphere(name + "_skull", (0, 0, 0), 0.36, hc, parent=self.head, scale=(0.95, 1.1, 0.95), seg=18, rings=10)
        if kind == "wolf":
            K.sphere(name + "_snout", (0, -0.42, -0.08), 0.2, col, parent=self.head, scale=(0.8, 1.5, 0.7))
            K.sphere(name + "_nose", (0, -0.70, -0.02), 0.07, "black", parent=self.head)
            for sd in (-1, 1):
                K.poly_prism(name + "_ear%d" % sd, [(-0.12, 0), (0.12, 0), (0, 0.32)], 0.08, dk,
                             loc=(0.2 * sd, 0.02, 0.22), rot=(math.pi / 2, 0, 0), parent=self.head)
        elif kind == "lion":
            K.sphere(name + "_mane", (0, 0.12, 0.02), 0.55, "mane", parent=self.head, scale=(1.1, 0.6, 1.1), seg=16, rings=8)
            K.sphere(name + "_snout", (0, -0.36, -0.1), 0.2, "cream", parent=self.head, scale=(1.0, 0.9, 0.75))
            K.sphere(name + "_nose", (0, -0.52, -0.02), 0.07, "mane", parent=self.head)
        else:
            for sd in (-1, 1):
                K.sphere(name + "_ear%d" % sd, (0.36 * sd, 0.05, 0.08), 0.1, "black", parent=self.head, scale=(2.0, 0.7, 0.7))
            K.sphere(name + "_tuft", (0, 0.05, 0.3), 0.2, "wool", parent=self.head)
        self.jw = K.box(name + "_jaw", (0, -0.5 if kind == "wolf" else -0.4, -0.22), (0.22, 0.32, 0.06), "red",
                        parent=self.head)
        K.hide(self.jw)
        self.eyes = []
        for sd in (-1, 1):
            ex = 0.16 * sd
            self.eyes.append(K.sphere(name + "_eye%d" % sd, (ex, -0.28, 0.12), 0.1, "eye", parent=self.head))
            K.sphere(name + "_pup%d" % sd, (ex * 1.15, -0.36, 0.12), 0.05, "black", parent=self.head)
        self.legs = []
        for k, (x, y) in enumerate(((-0.28, -0.55), (0.28, -0.55), (-0.28, 0.55), (0.28, 0.55))):
            hp = K.empty(name + "_leg%d" % k, (x, y, 0.85), self.body)
            K.cyl(name + "_shin%d" % k, (0, 0, -0.42), 0.11, 0.85, leg_col, parent=hp)
            self.legs.append(hp)
        self.tail = K.empty(name + "_tl", (0, 0.85, 1.15), self.body)
        if kind == "wolf":
            K.sphere(name + "_tail", (0, 0.35, 0.05), 0.2, dk, parent=self.tail, scale=(0.8, 2.2, 0.8))
        elif kind == "lion":
            K.cyl(name + "_tail", (0, 0.4, 0), 0.05, 0.8, col, parent=self.tail, rot=(math.pi / 2, 0, 0))
            K.sphere(name + "_tuftt", (0, 0.82, 0), 0.12, "mane", parent=self.tail)
        else:
            K.sphere(name + "_tail", (0, 0.1, 0), 0.18, "wool", parent=self.tail)

    def walk(self, t, speed=1.0, head=0.0, wag=0.3):
        ph = t * 2 * math.pi * 1.8 * speed
        mv = 1.0 if speed > 0 else 0.0
        for k, hp in enumerate(self.legs):
            hp.rotation_euler = (0.45 * mv * math.sin(ph + (0, math.pi, math.pi, 0)[k]), 0, 0)
        self.body.location.z = 0.06 * abs(math.sin(ph)) * mv
        self.neck.rotation_euler = (0.08 * math.sin(ph) * mv + head, 0, 0)
        self.tail.rotation_euler = (0.2, 0, wag * math.sin(t * 9))

    def jaw(self, u):
        K.hide(self.jw, u < 0.05)
        self.jw.scale.z = 1 + 3 * u

    def look(self, yaw):
        self.neck.rotation_euler.z = yaw


def hay(name, loc=(0, 0, 0), s=1.0, parent=None):
    """bundle of fresh grass tied with a red band (one object for the stalks)."""
    root = K.empty(name, loc, parent, scale=s)
    parts = [K.cyl(name + "_st", (0, 0, 0.55), 0.42, 1.1, "hay", parent=root, r2=0.3)]
    for k in range(7):
        a = 2 * math.pi * k / 7
        parts.append(K.sphere(name + "_tip%d" % k, (0.3 * math.cos(a), 0.3 * math.sin(a), 1.15), 0.25, "grass",
                              parent=root, scale=(1, 1, 1.4)))
    K.torus(name + "_band", (0, 0, 0.55), 0.39, 0.06, "red", parent=root)
    return root


class Boat:
    def __init__(self, root, oar):
        self.root, self.oar = root, oar


def boat(name, loc=(0, 0, 0), rot=0.0, s=1.0):
    """little wooden rowing boat facing -y, floor at z = 0.35 (local). Returns Boat(root, oar)."""
    root = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    hull = K.box(name + "_hull", (0, 0, 0.4), (2.6, 5.2, 0.8), "wood", parent=root, bevel=0.25)
    cut = K.box(name + "_cut", (0, 0, 0.9), (2.2, 4.8, 1.0), "wood", parent=root)
    cut.hide_render = True
    md = hull.modifiers.new("in", "BOOLEAN")
    md.operation = "DIFFERENCE"
    md.solver = "FAST"
    md.object = cut
    K.box(name + "_floor", (0, 0, 0.42), (2.0, 4.4, 0.06), "wood_d", parent=root)
    K.box(name + "_rim", (0, 0, 0.82), (2.6, 0.12, 0.08), "red", parent=root)
    K.box(name + "_seat", (0, 1.2, 0.7), (2.3, 0.5, 0.08), "wood_d", parent=root)
    oar = K.empty(name + "_oarp", (1.25, 0.6, 0.85), root)
    K.cyl_between(name + "_oar", (0, 0, 0), (1.6, -0.2, -0.9), 0.05, "wood_d", parent=oar)
    K.box(name + "_blade", (1.7, -0.22, -1.0), (0.12, 0.5, 0.35), "wood_d", parent=oar)
    return Boat(root, oar)


def row(b, t, k=1.0):
    b.oar.rotation_euler = (0, 0, 0.45 * math.sin(t * 6) * k)
    b.root.rotation_euler.x = 0.02 * math.sin(t * 2.3)


def river_scene(S, bank=8.0, width=4.6, trees=True, seed=2, flowers=False):
    """river along x; near bank y < -width, far bank y > width; water surface z = 0, banks top z = 0.35."""
    rnd = random.Random(seed)
    K.box("bank_n", (0, -bank - width - 4, -0.5 + 0.35), (200, 2 * bank + 8, 1.0), "grass")
    K.box("bank_f", (0, bank + width + 4, -0.5 + 0.35), (200, 2 * bank + 8, 1.0), "grass")
    S.water = K.box("river", (0, 0, -0.6), (200, 2 * width + 0.4, 1.2), "water")
    K.box("riverbed", (0, 0, -2.0), (200, 2 * width + 2, 0.4), "water_d")
    for sd in (-1, 1):
        K.box("shore%d" % sd, (0, sd * (width + 0.25), -0.05), (200, 0.5, 0.8), "sand")
    if trees:
        for i in range(16):
            sd = 1 if i % 2 else -1
            x = rnd.uniform(-40, 40)
            y = sd * rnd.uniform(width + 6, width + 26) if sd > 0 else -rnd.uniform(width + 16, width + 34)
            tree("tr%d" % i, (x, y, 0.35), h=rnd.uniform(2.5, 4.2), seed=i)
    if flowers:
        for i in range(26):
            sd = 1 if i % 2 else -1
            K.sphere("fl%d" % i, (rnd.uniform(-25, 25), sd * rnd.uniform(width + 1.0, width + 12), 0.4), 0.16,
                     ("yellow", "pink", "white", "orange")[i % 4], seg=8, rings=5)
    for i in range(8):
        sd = 1 if i % 2 else -1
        K.rock("rk%d" % i, (rnd.uniform(-20, 20), sd * (width + rnd.uniform(0.3, 1.2)), 0.1), rnd.uniform(0.25, 0.5),
               "stone_d", seed=i)


def tree(name, loc, h=3.5, seed=0):
    root = K.empty(name, loc)
    K.cyl(name + "_tr", (0, 0, h * 0.35), 0.22 * h / 3.5, h * 0.7, "wood", parent=root)
    rnd = random.Random(seed)
    for k in range(3):
        K.sphere(name + "_lf%d" % k, (rnd.uniform(-0.4, 0.4), rnd.uniform(-0.4, 0.4), h * (0.75 + 0.18 * k)),
                 h * (0.36 - 0.06 * k), ("green", "grass_d", "weed")[k], seg=14, rings=8, parent=root)
    return root


def cloud_puff(name, loc, s=1.0, m="white"):
    root = K.empty(name, loc, scale=s)
    for k, (x, z, r) in enumerate(((0, 0, 1.0), (1.0, -0.2, 0.75), (-1.0, -0.2, 0.8), (0.4, 0.5, 0.7))):
        K.sphere(name + "_%d" % k, (x, 0, z), r, m, parent=root, seg=12, rings=8)
    return root


def arrow3d(name, p0, p1, m="yellow", r=0.18, head=0.55):
    """flat-ish fat arrow from p0 to p1 (a shaft cylinder + cone head), one object."""
    dx, dy, dz = (p1[i] - p0[i] for i in range(3))
    L = math.sqrt(dx * dx + dy * dy + dz * dz)
    u = (dx / L, dy / L, dz / L)
    pm = tuple(p1[i] - u[i] * head for i in range(3))
    a = K.cyl_between(name, p0, pm, r, m)
    c = K.cyl_between(name + "_h", pm, p1, r * 2.6, m, r2=0.01)
    return K.join([a, c], name)


def submarine(name, loc=(0, 0, 0), s=1.0, rot=0.0, col="yellow"):
    """cartoon submarine along x: hull + nose/tail caps + sail + fins + propeller; returns the root empty."""
    root = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    K.cyl(name + "_hull", (0, 0, 0), 1.0, 6.0, col, rot=(0, math.pi / 2, 0), parent=root, verts=28)
    for sd in (-1, 1):
        K.sphere(name + "_cap%d" % sd, (3.0 * sd, 0, 0), 1.0, col, parent=root, scale=(1.4 if sd > 0 else 1.0, 1, 1),
                 seg=24, rings=14)
    K.box(name + "_sail", (0.6, 0, 1.25), (1.6, 0.55, 1.1), col, parent=root, bevel=0.2)
    K.cyl(name + "_scope", (0.9, 0, 2.2), 0.07, 0.9, "dark", parent=root)
    for sd in (-1, 1):
        K.box(name + "_fin%d" % sd, (-3.6, 0.7 * sd, 0), (0.7, 0.9, 0.1), "orange", parent=root)
    K.box(name + "_rud", (-3.6, 0, 0.6), (0.7, 0.1, 0.9), "orange", parent=root)
    for k in range(3):
        K.sphere(name + "_win%d" % k, (1.6 - 1.4 * k, -0.93, 0.2), 0.28, "glass", parent=root, scale=(1, 0.3, 1),
                 seg=14, rings=8)
    return root
