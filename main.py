import pygame
import random
import math
import sys

pygame.init()

WIDTH, HEIGHT = 950, 650
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Voxel Cozy Bakery — Soft Day/Night Cycle")
clock = pygame.time.Clock()

# Palette Voxel Boulangerie Nocturne & Pâtisseries Pastel
NIGHT_SKY = (15, 19, 38)
DAWN_SKY = (74, 58, 92)
MORNING_SKY = (132, 198, 242)
DUSK_SKY = (92, 52, 86)
MORNING_GOLD = (255, 224, 148)
WALL_CREAM = (54, 44, 52)
WOOD_LIGHT = (196, 142, 92)
WOOD_DARK = (142, 96, 60)
COCOA_BROWN = (108, 64, 42)
COCOA_CREAM = (252, 244, 232)
REGISTER_MINT = (118, 196, 172)
REGISTER_DARK = (72, 132, 118)
COIN_GOLD = (255, 218, 84)
COIN_SHINE = (255, 246, 188)
GLASS_TINT = (188, 228, 255)
SHOWCASE_WARM = (255, 224, 138)
FLOOR_DARK = (42, 34, 44)
FLOOR_ACCENT = (68, 52, 62)
STRING_BULB = (255, 224, 122)
PASTEL_BULBS = [(255, 168, 206), (196, 162, 255), (146, 238, 204), (255, 214, 148)]
RUG_ROSE = (168, 88, 118)
RUG_TRIM = (224, 146, 172)
OPEN_PINK = (255, 128, 182)
POT_TERRACOTTA = (198, 108, 82)
POT_RIM = (224, 132, 102)
LEAF_MINT = (114, 204, 148)
LEAF_SAGE = (84, 166, 124)
LEAF_BLOOM = (255, 152, 196)
WATER_DROP = (130, 216, 255)
STEAM_WHITE = (232, 240, 255)
RAIN_BLUE = (146, 198, 255)
CAT_CREAM = (246, 238, 224)
CAT_GINGER = (238, 166, 104)
PUPPY_CARAMEL = (214, 154, 98)
PUPPY_EAR = (132, 82, 48)
OUTLINE = (20, 18, 28)
TEXT_COLOR = (248, 246, 255)
GRAY = (146, 152, 178)

PASTRY_TYPES = [
    {"name": "Croissant", "main": (244, 182, 88), "top": (255, 216, 132)},
    {"name": "Tartelette Fraise", "main": (248, 214, 158), "top": (255, 118, 156)},
    {"name": "Macaron Lavande", "main": (196, 158, 252), "top": (232, 206, 255)},
    {"name": "Cupcake Menthe", "main": (232, 194, 148), "top": (132, 228, 188)},
]

CUSTOMER_STYLES = [
    {"body": (255, 186, 208), "ear": (255, 154, 186), "cheeks": (255, 128, 168)},
    {"body": (248, 246, 255), "ear": (214, 210, 228), "cheeks": (255, 158, 188)},
    {"body": (218, 174, 134), "ear": (176, 132, 94), "cheeks": (255, 152, 168)},
]

font_medium = pygame.font.SysFont("Arial", 20, bold=True)
font_small = pygame.font.SysFont("Arial", 14)
font_tiny = pygame.font.SysFont("Arial", 11, bold=True)
font_zzz = pygame.font.SysFont("Arial", 13, bold=True)


def lerp_color(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


class DayNightCycle:
    def __init__(self):
        # 0.0 -> Nuit, 0.25 -> Aube, 0.5 -> Matin doré, 0.75 -> Crépuscule
        self.phase = 0.46  # Démarre juste avant la lumière dorée du matin
        self.speed = 0.00018
        self.auto = True

    def update(self):
        if self.auto:
            self.phase = (self.phase + self.speed) % 1.0

    def set_morning_gold(self):
        self.phase = 0.50

    def get_sky_color(self):
        p = self.phase
        if p < 0.25:
            return lerp_color(NIGHT_SKY, DAWN_SKY, p / 0.25)
        if p < 0.50:
            return lerp_color(DAWN_SKY, MORNING_SKY, (p - 0.25) / 0.25)
        if p < 0.75:
            return lerp_color(MORNING_SKY, DUSK_SKY, (p - 0.50) / 0.25)
        return lerp_color(DUSK_SKY, NIGHT_SKY, (p - 0.75) / 0.25)

    def get_morning_factor(self):
        # Pic autour de 0.50 (matin doré)
        return max(0.0, 1.0 - abs(self.phase - 0.50) / 0.28)

    def get_night_factor(self):
        # Pic autour de 0.0 / 1.0 (nuit)
        dist = min(self.phase, 1.0 - self.phase)
        return max(0.0, 1.0 - dist / 0.26)

    def get_overlay_tint(self):
        p = self.phase
        if p < 0.25:
            return (36, 28, 72, int(68 * (1.0 - p / 0.25)))
        if p < 0.55:
            t = 1.0 - abs(p - 0.45) / 0.18
            return (255, 212, 128, int(36 * max(0.0, t)))
        if p < 0.80:
            return (214, 118, 128, int(34 * (1.0 - abs(p - 0.68) / 0.14)))
        return (28, 24, 64, int(58 * ((p - 0.80) / 0.20)))

    def get_label(self):
        p = self.phase
        if p < 0.18 or p >= 0.88:
            return "Nuit"
        if p < 0.36:
            return "Aube"
        if p < 0.64:
            return "Matin doré"
        return "Crépuscule"


class PixelHeart:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.vy = random.uniform(-1.15, -0.75)
        self.life = 72
        self.max_life = 72

    def update(self):
        self.y += self.vy
        self.life -= 1

    def draw(self, surface):
        if self.life <= 0:
            return
        alpha = max(0, min(255, int((self.life / self.max_life) * 255)))
        s = pygame.Surface((16, 14), pygame.SRCALPHA)
        col = (255, 112, 162, alpha)
        pixels = [
            (1, 0), (2, 0), (4, 0), (5, 0),
            (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1),
            (1, 2), (2, 2), (3, 2), (4, 2), (5, 2),
            (2, 3), (3, 3), (4, 3),
            (3, 4),
        ]
        for px, py in pixels:
            pygame.draw.rect(s, col, (px * 2, py * 2, 2, 2))
        surface.blit(s, (int(self.x) - 7, int(self.y) - 6))


class WaterDroplet:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.vy = random.uniform(1.4, 2.3)
        self.life = 26

    def update(self):
        self.y += self.vy
        self.life -= 1

    def draw(self, surface):
        if self.life <= 0:
            return
        ix, iy = int(self.x), int(self.y)
        pygame.draw.rect(surface, OUTLINE, (ix - 2, iy - 2, 6, 8))
        pygame.draw.rect(surface, WATER_DROP, (ix - 1, iy - 1, 4, 6))


class VoxelPlanter:
    def __init__(self, x, base_y, scale=1.0, has_flower=False):
        self.x = float(x)
        self.base_y = float(base_y)
        self.scale = scale
        self.has_flower = has_flower
        self.phase = random.uniform(0, math.pi * 2)
        self.water_timer = 0

    def get_rect(self):
        w = int(28 * self.scale)
        h = int(42 * self.scale)
        return pygame.Rect(int(self.x - w // 2), int(self.base_y - h), w, h)

    def water(self, droplets, hearts):
        self.water_timer = 35
        for _ in range(4):
            droplets.append(WaterDroplet(self.x + random.randint(-9, 9), self.base_y - 34 * self.scale))
        for _ in range(2):
            hearts.append(PixelHeart(self.x + random.randint(-8, 8), self.base_y - 42 * self.scale))

    def update(self):
        self.phase += 0.045
        if self.water_timer > 0:
            self.water_timer -= 1

    def draw(self, surface):
        ix, iy = int(self.x), int(self.base_y)
        sway = int(math.sin(self.phase) * 2)
        s = self.scale

        pot_w = int(22 * s)
        pot_h = int(16 * s)
        rim_w = int(26 * s)

        pygame.draw.rect(surface, OUTLINE, (ix - pot_w // 2, iy - pot_h, pot_w, pot_h))
        pygame.draw.rect(surface, POT_TERRACOTTA, (ix - pot_w // 2 + 2, iy - pot_h + 2, pot_w - 4, pot_h - 3))
        pygame.draw.rect(surface, OUTLINE, (ix - rim_w // 2, iy - pot_h - 4, rim_w, 6))
        pygame.draw.rect(surface, POT_RIM, (ix - rim_w // 2 + 2, iy - pot_h - 3, rim_w - 4, 4))

        leaf_col = LEAF_MINT if self.water_timer == 0 else (138, 236, 178)
        pygame.draw.rect(surface, OUTLINE, (ix - 2 + sway // 2, iy - pot_h - 14, 5, 11))
        pygame.draw.rect(surface, LEAF_SAGE, (ix - 1 + sway // 2, iy - pot_h - 13, 3, 9))

        for ox, oy, w, h in [
            (-11, -24, 10, 9),
            (1, -24, 10, 9),
            (-6, -32, 12, 10),
        ]:
            lx = ix + int(ox * s) + sway
            ly = iy + int(oy * s)
            lw = max(6, int(w * s))
            lh = max(6, int(h * s))
            pygame.draw.rect(surface, OUTLINE, (lx - 1, ly - 1, lw + 2, lh + 2))
            pygame.draw.rect(surface, leaf_col, (lx, ly, lw, lh))

        if self.has_flower:
            fx = ix + sway
            fy = iy - int(37 * s)
            pygame.draw.rect(surface, OUTLINE, (fx - 4, fy - 4, 8, 8))
            pygame.draw.rect(surface, LEAF_BLOOM, (fx - 3, fy - 3, 6, 6))
            pygame.draw.rect(surface, COIN_SHINE, (fx - 1, fy - 1, 2, 2))


class GoldenCoin:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.vx = random.uniform(-1.2, 1.2)
        self.vy = random.uniform(-2.6, -1.5)
        self.gravity = 0.09
        self.life = 64
        self.max_life = 64
        self.spin = random.uniform(0, math.pi * 2)

    def update(self):
        self.spin += 0.24
        self.vy += self.gravity
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, surface):
        if self.life <= 0:
            return
        alpha = max(0, min(255, int((self.life / self.max_life) * 255)))
        width = max(4, int(abs(math.cos(self.spin)) * 12))
        s = pygame.Surface((18, 18), pygame.SRCALPHA)
        cx = 9 - width // 2
        pygame.draw.rect(s, (*OUTLINE, alpha), (cx - 1, 2, width + 2, 14))
        pygame.draw.rect(s, (*COIN_GOLD, alpha), (cx, 3, width, 12))
        if width >= 7:
            pygame.draw.rect(s, (*COIN_SHINE, alpha), (cx + 2, 5, 2, 8))
        surface.blit(s, (int(self.x) - 9, int(self.y) - 9))


class CafeTable:
    def __init__(self, x, y, style):
        self.x = float(x)
        self.y = float(y)
        self.width = 88
        self.height = 28
        self.style = style
        self.has_treat = True

    def get_rect(self):
        return pygame.Rect(int(self.x - self.width // 2), int(self.y - 14), self.width, 36)

    def place_treat(self, style=None):
        self.has_treat = True
        if style is not None:
            self.style = style

    def draw(self, surface):
        ix, iy = int(self.x), int(self.y)

        for sx in (-52, 52):
            pygame.draw.rect(surface, OUTLINE, (ix + sx - 10, iy - 4, 20, 12))
            pygame.draw.rect(surface, WOOD_DARK, (ix + sx - 8, iy - 2, 16, 8))

        pygame.draw.rect(surface, OUTLINE, (ix - 44, iy - 14, 88, 22))
        pygame.draw.rect(surface, WOOD_LIGHT, (ix - 42, iy - 12, 84, 14))
        pygame.draw.rect(surface, WOOD_DARK, (ix - 42, iy + 2, 84, 5))

        pygame.draw.rect(surface, OUTLINE, (ix - 34, iy + 8, 8, 12))
        pygame.draw.rect(surface, OUTLINE, (ix + 26, iy + 8, 8, 12))

        pygame.draw.rect(surface, OUTLINE, (ix - 24, iy - 22, 12, 10))
        pygame.draw.rect(surface, COCOA_BROWN, (ix - 22, iy - 20, 8, 7))
        pygame.draw.rect(surface, COCOA_CREAM, (ix - 22, iy - 24, 8, 3))

        if self.has_treat:
            pygame.draw.rect(surface, OUTLINE, (ix + 8, iy - 21, 16, 9))
            pygame.draw.rect(surface, self.style["main"], (ix + 10, iy - 19, 12, 6))
            pygame.draw.rect(surface, self.style["top"], (ix + 10, iy - 22, 12, 4))


class WallCuckooClock:
    def __init__(self, x, y):
        self.x = int(x)
        self.y = int(y)
        self.bird_timer = 0

    def get_rect(self):
        return pygame.Rect(self.x - 24, self.y - 34, 48, 68)

    def chime(self):
        self.bird_timer = 55

    def update(self):
        if self.bird_timer > 0:
            self.bird_timer -= 1

    def draw(self, surface, ticks):
        swing = int(math.sin(ticks * 0.005) * 6)
        pygame.draw.line(surface, WOOD_LIGHT, (self.x, self.y + 18), (self.x + swing, self.y + 42), 2)
        pygame.draw.rect(surface, COIN_GOLD, (self.x + swing - 4, self.y + 40, 8, 8))

        pygame.draw.rect(surface, OUTLINE, (self.x - 20, self.y - 24, 40, 44))
        pygame.draw.rect(surface, WOOD_DARK, (self.x - 18, self.y - 22, 36, 40))

        pygame.draw.polygon(
            surface,
            WOOD_LIGHT,
            [(self.x - 25, self.y - 20), (self.x, self.y - 36), (self.x + 25, self.y - 20)],
        )
        pygame.draw.polygon(
            surface,
            OUTLINE,
            [(self.x - 25, self.y - 20), (self.x, self.y - 36), (self.x + 25, self.y - 20)],
            2,
        )

        pygame.draw.rect(surface, OUTLINE, (self.x - 11, self.y - 6, 22, 22))
        pygame.draw.rect(surface, COCOA_CREAM, (self.x - 9, self.y - 4, 18, 18))
        sec_ang = ticks * 0.002
        pygame.draw.line(surface, OUTLINE, (self.x, self.y + 5), (self.x + int(math.cos(sec_ang) * 7), self.y + 5 + int(math.sin(sec_ang) * 7)), 2)
        pygame.draw.line(surface, OUTLINE, (self.x, self.y + 5), (self.x, self.y), 2)

        pygame.draw.rect(surface, OUTLINE, (self.x - 6, self.y - 18, 12, 10))
        if self.bird_timer > 0:
            pygame.draw.rect(surface, COIN_GOLD, (self.x - 5, self.y - 17, 10, 8))
            pygame.draw.rect(surface, (255, 138, 72), (self.x + 4, self.y - 14, 4, 3))
            pygame.draw.rect(surface, OUTLINE, (self.x + 1, self.y - 15, 2, 2))


class CounterCandle:
    def __init__(self, x, y):
        self.x = int(x)
        self.y = int(y)
        self.phase = random.uniform(0, math.pi * 2)

    def draw(self, surface, ticks):
        flicker = math.sin(ticks * 0.015 + self.phase)
        halo_r = 20 + int(flicker * 3)
        halo = pygame.Surface((halo_r * 2, halo_r * 2), pygame.SRCALPHA)
        pygame.draw.circle(halo, (*COIN_GOLD, 48), (halo_r, halo_r), halo_r)
        surface.blit(halo, (self.x - halo_r, self.y - 22 - halo_r))

        pygame.draw.rect(surface, OUTLINE, (self.x - 5, self.y - 16, 10, 16))
        pygame.draw.rect(surface, COCOA_CREAM, (self.x - 3, self.y - 14, 6, 12))
        fy = self.y - 22 + int(flicker)
        pygame.draw.rect(surface, (255, 162, 68), (self.x - 3, fy, 6, 6))
        pygame.draw.rect(surface, COIN_SHINE, (self.x - 1, fy + 2, 2, 3))


class CakeShowcase:
    def __init__(self, x, bottom_y):
        self.x = float(x)
        self.bottom_y = float(bottom_y)
        self.width = 216
        self.height = 68
        self.boost_timer = 0
        self.pulse_phase = 0.0
        self.cakes = [
            {"tier": 0, "offset_x": -74, "style": PASTRY_TYPES[0]},
            {"tier": 0, "offset_x": -22, "style": PASTRY_TYPES[1]},
            {"tier": 0, "offset_x": 30, "style": PASTRY_TYPES[2]},
            {"tier": 0, "offset_x": 74, "style": PASTRY_TYPES[3]},
            {"tier": 1, "offset_x": -56, "style": PASTRY_TYPES[1]},
            {"tier": 1, "offset_x": 0, "style": PASTRY_TYPES[2]},
            {"tier": 1, "offset_x": 56, "style": PASTRY_TYPES[0]},
        ]

    def get_rect(self):
        return pygame.Rect(
            int(self.x - self.width // 2),
            int(self.bottom_y - self.height),
            self.width,
            self.height,
        )

    def trigger_glow(self):
        self.boost_timer = 35
        for cake in self.cakes:
            if random.random() < 0.65:
                cake["style"] = random.choice(PASTRY_TYPES)

    def update(self):
        self.pulse_phase += 0.05
        if self.boost_timer > 0:
            self.boost_timer -= 1

    def draw(self, surface):
        rect = self.get_rect()
        pulse = 0.88 + 0.12 * math.sin(self.pulse_phase)
        glow_alpha = 72 if self.boost_timer > 0 else 38

        halo = pygame.Surface((rect.width + 64, rect.height + 44), pygame.SRCALPHA)
        pygame.draw.rect(
            halo,
            (*SHOWCASE_WARM, int(glow_alpha * pulse)),
            (16, 12, rect.width + 32, rect.height + 20),
        )
        surface.blit(halo, (rect.left - 32, rect.top - 22))

        inner_surface = pygame.Surface((rect.width - 8, rect.height - 10), pygame.SRCALPHA)
        pygame.draw.rect(inner_surface, (*SHOWCASE_WARM, 46 if self.boost_timer == 0 else 86), (0, 0, rect.width - 8, rect.height - 10))
        pygame.draw.rect(inner_surface, (*GLASS_TINT, 34), (0, 0, rect.width - 8, rect.height - 10))
        surface.blit(inner_surface, (rect.left + 4, rect.top + 6))

        pygame.draw.rect(surface, COIN_SHINE, (rect.left + 8, rect.top + 4, rect.width - 16, 4))

        mid_y = rect.top + rect.height // 2 + 2
        pygame.draw.rect(surface, WOOD_LIGHT, (rect.left + 6, mid_y, rect.width - 12, 3))

        for cake in self.cakes:
            cx = int(self.x + cake["offset_x"])
            cy = (rect.bottom - 12) if cake["tier"] == 0 else (mid_y - 9)
            st = cake["style"]
            pygame.draw.rect(surface, OUTLINE, (cx - 10, cy - 10, 20, 10))
            pygame.draw.rect(surface, st["main"], (cx - 9, cy - 9, 18, 8))
            pygame.draw.rect(surface, st["top"], (cx - 9, cy - 11, 18, 4))

        pygame.draw.line(surface, (255, 255, 255), (rect.left + 16, rect.top + 14), (rect.left + 38, rect.bottom - 12), 2)
        pygame.draw.line(surface, (235, 248, 255), (rect.right - 48, rect.top + 12), (rect.right - 26, rect.bottom - 14), 2)

        pygame.draw.rect(surface, OUTLINE, rect, 3)
        pygame.draw.rect(surface, WOOD_DARK, (rect.left, rect.bottom - 6, rect.width, 6))


class CashRegister:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.pop_timer = 0

    def get_rect(self):
        return pygame.Rect(int(self.x) - 22, int(self.y) - 34, 44, 36)

    def trigger_pop(self, coins=None, count=0):
        self.pop_timer = 18
        if coins is not None and count > 0:
            for _ in range(count):
                coins.append(GoldenCoin(self.x + random.randint(-8, 8), self.y - 30))

    def update(self):
        if self.pop_timer > 0:
            self.pop_timer -= 1

    def draw(self, surface):
        ix, iy = int(self.x), int(self.y)
        drawer_offset = 5 if self.pop_timer > 0 else 0

        if self.pop_timer > 0:
            halo = pygame.Surface((68, 68), pygame.SRCALPHA)
            pygame.draw.circle(halo, (*COIN_GOLD, 55), (34, 34), 32)
            surface.blit(halo, (ix - 34, iy - 24 - 34))

        pygame.draw.rect(surface, OUTLINE, (ix - 21, iy - 10 + drawer_offset, 42, 10))
        pygame.draw.rect(surface, REGISTER_DARK, (ix - 19, iy - 8 + drawer_offset, 38, 6))
        pygame.draw.rect(surface, COIN_GOLD, (ix - 4, iy - 6 + drawer_offset, 8, 2))

        pygame.draw.rect(surface, OUTLINE, (ix - 19, iy - 28, 38, 20))
        pygame.draw.rect(surface, REGISTER_MINT, (ix - 17, iy - 26, 34, 16))

        pygame.draw.rect(surface, OUTLINE, (ix - 12, iy - 36, 24, 10))
        pygame.draw.rect(surface, COIN_SHINE, (ix - 10, iy - 34, 20, 6))
        for kx in (-12, -5, 2, 9):
            pygame.draw.rect(surface, OUTLINE, (ix + kx, iy - 16, 4, 4))


class WindowRainDrop:
    def __init__(self, win_rect):
        self.win_rect = win_rect
        self.x = float(random.randint(win_rect.left + 8, win_rect.right - 8))
        self.y = float(random.randint(win_rect.top + 4, win_rect.bottom - 20))
        self.speed = random.uniform(3.2, 5.2)
        self.length = random.randint(8, 14)

    def update(self):
        self.y += self.speed
        self.x -= 0.4
        if self.y > self.win_rect.bottom - 4:
            self.y = float(self.win_rect.top + 4)
            self.x = float(random.randint(win_rect.left + 8, win_rect.right - 8))

    def draw(self, surface):
        ix, iy = int(self.x), int(self.y)
        pygame.draw.line(surface, RAIN_BLUE, (ix, iy), (ix - 1, iy + self.length), 2)


class SteamPuff:
    def __init__(self, x, y, tint=STEAM_WHITE):
        self.x = float(x)
        self.y = float(y)
        self.vy = random.uniform(-0.95, -0.45)
        self.vx = random.uniform(-0.25, 0.25)
        self.size = random.choice([6, 8])
        self.tint = tint
        self.life = 55
        self.max_life = 55

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, surface):
        if self.life <= 0:
            return
        alpha = max(0, min(170, int((self.life / self.max_life) * 170)))
        s = pygame.Surface((self.size + 4, self.size + 4), pygame.SRCALPHA)
        pygame.draw.rect(s, (*self.tint, alpha), (2, 2, self.size, self.size))
        surface.blit(s, (int(self.x) - self.size // 2, int(self.y) - self.size // 2))


class ZzzNote:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.vx = 0.35
        self.vy = -0.65
        self.life = 65
        self.max_life = 65

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

    def draw(self, surface):
        if self.life <= 0:
            return
        alpha = max(0, min(255, int((self.life / self.max_life) * 255)))
        txt = font_zzz.render("z", True, (225, 232, 255))
        s = pygame.Surface(txt.get_size(), pygame.SRCALPHA)
        s.blit(txt, (0, 0))
        s.set_alpha(alpha)
        surface.blit(s, (int(self.x), int(self.y)))


class SleepyVoxelCat:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.breath_phase = 0.0
        self.zzz_timer = 0
        self.happy_timer = 0

    def get_rect(self):
        return pygame.Rect(int(self.x) - 20, int(self.y) - 22, 40, 24)

    def pet(self, hearts):
        self.happy_timer = 45
        for _ in range(4):
            hearts.append(PixelHeart(self.x + random.randint(-12, 12), self.y - 26))

    def update(self, zzz_list):
        self.breath_phase += 0.06
        if self.happy_timer > 0:
            self.happy_timer -= 1
        self.zzz_timer += 1
        if self.zzz_timer >= 55 and self.happy_timer == 0:
            self.zzz_timer = 0
            zzz_list.append(ZzzNote(self.x + 12, self.y - 24))

    def draw(self, surface):
        ix, iy = int(self.x), int(self.y)
        breathe = int(math.sin(self.breath_phase) * 1.5)

        pygame.draw.rect(surface, OUTLINE, (ix - 22, iy - 8, 12, 7))
        pygame.draw.rect(surface, CAT_GINGER, (ix - 20, iy - 7, 9, 5))

        pygame.draw.rect(surface, OUTLINE, (ix - 14, iy - 14 - breathe, 28, 14 + breathe))
        pygame.draw.rect(surface, CAT_CREAM, (ix - 12, iy - 12 - breathe, 24, 10 + breathe))
        pygame.draw.rect(surface, CAT_GINGER, (ix - 6, iy - 12 - breathe, 10, 6))

        pygame.draw.rect(surface, OUTLINE, (ix + 2, iy - 22 - breathe, 16, 13))
        pygame.draw.rect(surface, CAT_CREAM, (ix + 4, iy - 20 - breathe, 12, 9))
        pygame.draw.rect(surface, OUTLINE, (ix + 5, iy - 26 - breathe, 4, 5))
        pygame.draw.rect(surface, CAT_GINGER, (ix + 6, iy - 25 - breathe, 2, 3))
        pygame.draw.rect(surface, OUTLINE, (ix + 12, iy - 26 - breathe, 4, 5))
        pygame.draw.rect(surface, CAT_GINGER, (ix + 13, iy - 25 - breathe, 2, 3))

        pygame.draw.rect(surface, OUTLINE, (ix + 6, iy - 15 - breathe, 3, 2))
        pygame.draw.rect(surface, OUTLINE, (ix + 11, iy - 15 - breathe, 3, 2))


class VoxelPuppy:
    def __init__(self, x, y):
        self.x = float(x)
        self.y = float(y)
        self.vx = random.choice([-1.4, 1.4])
        self.facing_right = self.vx > 0
        self.hop_phase = random.uniform(0, math.pi * 2)
        self.timer = random.randint(40, 95)

    def update(self, hearts, bounds):
        left, top, right, bottom = bounds
        self.hop_phase += 0.22
        self.timer -= 1
        if self.timer <= 0:
            self.timer = random.randint(45, 105)
            self.vx = random.uniform(-1.7, 1.7)
            if abs(self.vx) < 0.6:
                self.vx = 1.1 if random.random() < 0.5 else -1.1
            self.facing_right = self.vx >= 0

        self.x += self.vx
        if self.x < left + 35:
            self.x = left + 35
            self.vx = abs(self.vx)
            self.facing_right = True
        elif self.x > right - 35:
            self.x = right - 35
            self.vx = -abs(self.vx)
            self.facing_right = False

        if random.random() < 0.008:
            hearts.append(PixelHeart(self.x + random.randint(-8, 8), self.y - 32))

    def draw(self, surface):
        ix, iy = int(self.x), int(self.y)
        d = 1 if self.facing_right else -1
        hop = -abs(int(math.sin(self.hop_phase) * 5))
        wag = int(math.sin(self.hop_phase * 1.8) * 3)

        tail_x = ix - d * 15
        pygame.draw.rect(surface, OUTLINE, (tail_x - 2, iy - 16 + hop + wag, 6, 9))
        pygame.draw.rect(surface, PUPPY_EAR, (tail_x - 1, iy - 15 + hop + wag, 4, 7))

        pygame.draw.rect(surface, OUTLINE, (ix - 12, iy - 16 + hop, 24, 16))
        pygame.draw.rect(surface, PUPPY_CARAMEL, (ix - 10, iy - 14 + hop, 20, 12))

        hx = ix + d * 6
        pygame.draw.rect(surface, OUTLINE, (hx - 9, iy - 28 + hop, 18, 13))
        pygame.draw.rect(surface, PUPPY_CARAMEL, (hx - 7, iy - 26 + hop, 14, 9))
        ear_x = hx - d * 8
        pygame.draw.rect(surface, OUTLINE, (ear_x - 2, iy - 25 + hop, 6, 10))
        pygame.draw.rect(surface, PUPPY_EAR, (ear_x - 1, iy - 24 + hop, 4, 8))

        eye_x = hx + (2 if d == 1 else -4)
        pygame.draw.rect(surface, OUTLINE, (eye_x, iy - 23 + hop, 3, 3))


class VoxelPastry:
    def __init__(self, x, y, style):
        self.x = float(x)
        self.y = float(y)
        self.style = style
        self.phase = random.uniform(0, math.pi * 2)

    def draw(self, surface, ticks):
        bob = int(math.sin(ticks * 0.004 + self.phase) * 1.5)
        ix, iy = int(self.x), int(self.y + bob)

        pygame.draw.rect(surface, OUTLINE, (ix - 13, iy - 2, 26, 6))
        pygame.draw.rect(surface, (242, 244, 252), (ix - 11, iy - 1, 22, 4))

        pygame.draw.rect(surface, OUTLINE, (ix - 9, iy - 11, 18, 10))
        pygame.draw.rect(surface, self.style["main"], (ix - 8, iy - 10, 16, 8))
        pygame.draw.rect(surface, self.style["top"], (ix - 8, iy - 12, 16, 5))


class VoxelCustomer:
    def __init__(self, x, y, style):
        self.x = float(x)
        self.y = float(y)
        self.style = style
        self.vx = random.choice([-1.1, 1.1])
        self.facing_right = self.vx > 0
        self.hop_phase = random.uniform(0, math.pi * 2)
        self.timer = random.randint(55, 130)

    def update(self, pastries, tables, hearts, register, coins, bounds):
        left, top, right, bottom = bounds
        self.hop_phase += 0.14

        target = None
        if pastries:
            target = min(pastries, key=lambda p: math.hypot(p.x - self.x, p.y - self.y))

        earned = 0
        if target:
            dx = target.x - self.x
            dy = (target.y + 28) - self.y
            dist = math.hypot(dx, dy)
            if dist > 6:
                self.vx = (dx / dist) * 1.55
                vy = (dy / dist) * 1.05
                self.x += self.vx
                self.y += vy
                self.facing_right = self.vx >= 0
            if dist < 26:
                pastries.remove(target)
                earned = 10
                register.trigger_pop(coins, count=3)
                for _ in range(4):
                    hearts.append(PixelHeart(self.x + random.randint(-10, 10), self.y - 38))
        else:
            near_table = next((tb for tb in tables if math.hypot(tb.x - self.x, tb.y - self.y) < 34), None)
            if near_table and random.random() < 0.015:
                hearts.append(PixelHeart(self.x, self.y - 38))

            self.timer -= 1
            if self.timer <= 0:
                self.timer = random.randint(65, 145)
                self.vx = random.uniform(-1.2, 1.2)
                if abs(self.vx) < 0.4:
                    self.vx = 0.85 if random.random() < 0.5 else -0.85
                self.facing_right = self.vx >= 0
            self.x += self.vx

        self.x = max(left + 35, min(right - 35, self.x))
        self.y = max(top + 10, min(bottom - 10, self.y))
        return earned

    def draw(self, surface):
        ix, iy = int(self.x), int(self.y)
        d = 1 if self.facing_right else -1
        hop = -abs(int(math.sin(self.hop_phase) * 3))

        pygame.draw.rect(surface, OUTLINE, (ix - 11, iy - 18 + hop, 22, 18))
        pygame.draw.rect(surface, self.style["body"], (ix - 9, iy - 16 + hop, 18, 14))

        pygame.draw.rect(surface, OUTLINE, (ix - 10, iy - 32 + hop, 20, 15))
        pygame.draw.rect(surface, self.style["body"], (ix - 8, iy - 30 + hop, 16, 11))

        pygame.draw.rect(surface, OUTLINE, (ix - 8, iy - 39 + hop, 5, 8))
        pygame.draw.rect(surface, self.style["ear"], (ix - 7, iy - 38 + hop, 3, 6))
        pygame.draw.rect(surface, OUTLINE, (ix + 3, iy - 39 + hop, 5, 8))
        pygame.draw.rect(surface, self.style["ear"], (ix + 4, iy - 38 + hop, 3, 6))

        eye_x = ix + (3 if d == 1 else -5)
        pygame.draw.rect(surface, OUTLINE, (eye_x, iy - 25 + hop, 3, 3))
        pygame.draw.rect(surface, self.style["cheeks"], (ix + (5 if d == 1 else -7), iy - 21 + hop, 3, 2))


def draw_bakery_scene(
    surface,
    cycle,
    counter_top_y,
    floor_top_y,
    cocoa_cups,
    showcase,
    register,
    cuckoo,
    candles,
    tables,
    planters,
    win_rect,
    rain_drops,
    rain_on,
    pastel_lights,
    ticks,
):
    night_f = cycle.get_night_factor()
    morning_f = cycle.get_morning_factor()

    surface.fill(lerp_color(NIGHT_SKY, (24, 34, 58), morning_f))

    # Étoiles visibles surtout la nuit
    if night_f > 0.15:
        star_alpha = int(220 * night_f)
        for i in range(18):
            sx = (i * 97 + 120) % (WIDTH - 240) + 120
            sy = (i * 37 + 82) % 155 + 82
            if math.sin(ticks * 0.003 + i) > -0.25:
                s = pygame.Surface((4, 4), pygame.SRCALPHA)
                s.fill((238, 244, 255, star_alpha))
                surface.blit(s, (sx, sy))

    wall_col = lerp_color(WALL_CREAM, (108, 92, 96), morning_f * 0.8)
    pygame.draw.rect(surface, wall_col, (45, 72, WIDTH - 90, floor_top_y - 72))
    pygame.draw.rect(surface, OUTLINE, (45, 72, WIDTH - 90, floor_top_y - 72), 3)

    for shelf_y in (145, 215):
        pygame.draw.rect(surface, OUTLINE, (665, shelf_y, 185, 10))
        pygame.draw.rect(surface, WOOD_LIGHT, (667, shelf_y + 2, 181, 6))
        for j_idx, jar_col in enumerate([(255, 178, 208), (168, 232, 204), (255, 218, 122)]):
            jx = 685 + j_idx * 55
            pygame.draw.rect(surface, OUTLINE, (jx, shelf_y - 18, 18, 18))
            pygame.draw.rect(surface, jar_col, (jx + 2, shelf_y - 14, 14, 12))

    cuckoo.draw(surface, ticks)

    # Fenêtre avec ciel évolutif + lune/soleil doré du matin
    pygame.draw.rect(surface, OUTLINE, (win_rect.left - 3, win_rect.top - 3, win_rect.width + 6, win_rect.height + 6))
    pygame.draw.rect(surface, cycle.get_sky_color(), win_rect)

    if morning_f > 0.25:
        sun_glow = pygame.Surface((84, 84), pygame.SRCALPHA)
        pygame.draw.circle(sun_glow, (*MORNING_GOLD, int(90 * morning_f)), (42, 42), 38)
        surface.blit(sun_glow, (win_rect.right - 92, win_rect.top - 8))
        pygame.draw.rect(surface, MORNING_GOLD, (win_rect.right - 60, win_rect.top + 22, 24, 24))
    else:
        pygame.draw.rect(surface, (255, 232, 128), (win_rect.right - 58, win_rect.top + 20, 22, 22))
        pygame.draw.rect(surface, cycle.get_sky_color(), (win_rect.right - 48, win_rect.top + 22, 14, 14))

    if rain_on:
        for drop in rain_drops:
            drop.draw(surface)

    neon_pulse = 0.75 + 0.25 * math.sin(ticks * 0.004)
    sign_rect = pygame.Rect(win_rect.left + 16, win_rect.top + 18, 56, 22)
    sign_glow = pygame.Surface((sign_rect.width + 18, sign_rect.height + 18), pygame.SRCALPHA)
    pygame.draw.rect(sign_glow, (*OPEN_PINK, int(55 * neon_pulse)), (0, 0, sign_rect.width + 18, sign_rect.height + 18))
    surface.blit(sign_glow, (sign_rect.left - 9, sign_rect.top - 9))
    pygame.draw.rect(surface, OUTLINE, sign_rect)
    pygame.draw.rect(surface, OPEN_PINK, sign_rect, 2)
    open_txt = font_tiny.render("OPEN", True, (255, 224, 240))
    surface.blit(open_txt, (sign_rect.centerx - open_txt.get_width() // 2, sign_rect.centery - open_txt.get_height() // 2))

    pygame.draw.rect(surface, WOOD_DARK, (win_rect.centerx - 3, win_rect.top, 6, win_rect.height))
    pygame.draw.rect(surface, WOOD_DARK, (win_rect.left, win_rect.centery - 3, win_rect.width, 6))

    ledge_rect = pygame.Rect(win_rect.left - 12, win_rect.bottom, win_rect.width + 24, 10)
    pygame.draw.rect(surface, OUTLINE, ledge_rect)
    pygame.draw.rect(surface, WOOD_LIGHT, ledge_rect.inflate(-4, -4))

    # Guirlandes lumineuses (plus douces le matin, éclatantes la nuit)
    bulb_alpha = int(32 + 48 * max(night_f, 0.35))
    for idx, bx in enumerate(range(95, WIDTH - 90, 52)):
        by = 82 + int(math.sin(bx * 0.04) * 3)
        bcol = PASTEL_BULBS[idx % len(PASTEL_BULBS)] if pastel_lights else STRING_BULB
        glow = pygame.Surface((28, 28), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*bcol, bulb_alpha), (14, 14), 12)
        surface.blit(glow, (bx - 11, by - 11))
        pygame.draw.rect(surface, OUTLINE, (bx - 2, by - 2, 8, 8))
        pygame.draw.rect(surface, bcol, (bx - 1, by - 1, 6, 6))

    oven_x, oven_y = 115, 255
    pygame.draw.rect(surface, OUTLINE, (oven_x, oven_y, 92, 92))
    pygame.draw.rect(surface, WOOD_DARK, (oven_x + 3, oven_y + 3, 86, 86))
    pygame.draw.rect(surface, OUTLINE, (oven_x + 20, oven_y + 24, 52, 42))
    pygame.draw.rect(surface, (255, 166, 86), (oven_x + 23, oven_y + 27, 46, 36))

    pygame.draw.rect(surface, OUTLINE, (240, counter_top_y, 475, 54))
    pygame.draw.rect(surface, WOOD_LIGHT, (243, counter_top_y + 3, 469, 14))
    pygame.draw.rect(surface, WOOD_DARK, (243, counter_top_y + 17, 469, 34))

    k_x, k_y = 258, counter_top_y - 26
    pygame.draw.rect(surface, OUTLINE, (k_x, k_y, 24, 26))
    pygame.draw.rect(surface, COCOA_BROWN, (k_x + 2, k_y + 2, 20, 22))
    pygame.draw.rect(surface, STRING_BULB, (k_x + 8, k_y + 8, 8, 8))

    for cx, cy in cocoa_cups:
        pygame.draw.rect(surface, OUTLINE, (cx - 7, cy - 10, 14, 10))
        pygame.draw.rect(surface, COCOA_BROWN, (cx - 5, cy - 8, 10, 7))
        pygame.draw.rect(surface, COCOA_CREAM, (cx - 5, cy - 12, 10, 4))

    for cd in candles:
        cd.draw(surface, ticks)

    showcase.draw(surface)
    register.draw(surface)

    for pl in planters:
        pl.draw(surface)

    floor_d = lerp_color(FLOOR_DARK, (82, 68, 78), morning_f * 0.7)
    floor_a = lerp_color(FLOOR_ACCENT, (112, 90, 98), morning_f * 0.7)
    tile = 40
    for fx in range(0, WIDTH + tile, tile):
        for fy in range(floor_top_y, HEIGHT + tile, tile):
            col = floor_d if ((fx // tile) + (fy // tile)) % 2 == 0 else floor_a
            pygame.draw.rect(surface, col, (fx, fy, tile, tile))
            pygame.draw.rect(surface, OUTLINE, (fx, fy, tile, tile), 1)

    rug_rect = pygame.Rect(178, floor_top_y + 4, 92, 34)
    pygame.draw.rect(surface, OUTLINE, rug_rect)
    pygame.draw.rect(surface, RUG_ROSE, rug_rect.inflate(-6, -6))
    pygame.draw.rect(surface, RUG_TRIM, rug_rect.inflate(-16, -16), 2)

    for tb in tables:
        tb.draw(surface)

    # Rayons dorés du matin traversant la fenêtre
    if morning_f > 0.2:
        rays = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        ray_alpha = int(46 * morning_f)
        poly = [
            (win_rect.left + 20, win_rect.bottom),
            (win_rect.right - 20, win_rect.bottom),
            (WIDTH - 120, HEIGHT),
            (210, HEIGHT),
        ]
        pygame.draw.polygon(rays, (*MORNING_GOLD, ray_alpha), poly)
        surface.blit(rays, (0, 0))


counter_top_y = 395
floor_top_y = 475
walk_bounds = (60, floor_top_y + 12, WIDTH - 60, HEIGHT - 28)
win_rect = pygame.Rect(335, 92, 280, 155)

cycle = DayNightCycle()
showcase = CakeShowcase(518, counter_top_y + 2)
cuckoo = WallCuckooClock(205, 165)
candles = [CounterCandle(392, counter_top_y + 2), CounterCandle(642, counter_top_y + 2)]
planters = [
    VoxelPlanter(win_rect.left + 28, win_rect.bottom, scale=0.82, has_flower=True),
    VoxelPlanter(win_rect.right - 28, win_rect.bottom, scale=0.82, has_flower=False),
    VoxelPlanter(248, counter_top_y, scale=0.95, has_flower=True),
    VoxelPlanter(710, counter_top_y, scale=0.95, has_flower=True),
]
tables = [
    CafeTable(305, floor_top_y + 62, PASTRY_TYPES[0]),
    CafeTable(665, floor_top_y + 62, PASTRY_TYPES[2]),
]
pastries = [
    VoxelPastry(346, counter_top_y + 2, PASTRY_TYPES[0]),
    VoxelPastry(638, counter_top_y + 2, PASTRY_TYPES[1]),
]
cocoa_cups = [(296, counter_top_y + 2)]
register = CashRegister(686, counter_top_y + 2)
customers = [
    VoxelCustomer(360, floor_top_y + 52, CUSTOMER_STYLES[0]),
    VoxelCustomer(610, floor_top_y + 82, CUSTOMER_STYLES[1]),
]
puppies = [VoxelPuppy(500, floor_top_y + 92)]
sleepy_cat = SleepyVoxelCat(224, floor_top_y + 18)
rain_drops = [WindowRainDrop(win_rect) for _ in range(28)]
rain_on = True
pastel_lights = False
steam_puffs = []
droplets = []
coins = []
zzz_notes = []
hearts = []
steam_timer = 0
total_coins = 0

running = True
while running:
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = mouse_pos
            clicked_planter = next((pl for pl in planters if pl.get_rect().collidepoint(mx, my)), None)
            clicked_table = next((tb for tb in tables if tb.get_rect().collidepoint(mx, my)), None)
            if clicked_planter:
                clicked_planter.water(droplets, hearts)
            elif clicked_table:
                clicked_table.place_treat(random.choice(PASTRY_TYPES))
                for _ in range(3):
                    hearts.append(PixelHeart(clicked_table.x, clicked_table.y - 26))
            elif cuckoo.get_rect().collidepoint(mx, my):
                cuckoo.chime()
            elif register.get_rect().collidepoint(mx, my):
                total_coins += 5
                register.trigger_pop(coins, count=4)
            elif showcase.get_rect().collidepoint(mx, my):
                showcase.trigger_glow()
                if len(pastries) < 16:
                    pastries.append(
                        VoxelPastry(
                            random.choice([346, 638]) + random.randint(-10, 10),
                            counter_top_y + 2,
                            random.choice(PASTRY_TYPES),
                        )
                    )
            elif sleepy_cat.get_rect().collidepoint(mx, my):
                sleepy_cat.pet(hearts)
            elif 252 <= mx <= 290 and counter_top_y - 35 <= my <= counter_top_y + 15 and len(cocoa_cups) < 5:
                cocoa_cups.append((296 + len(cocoa_cups) * 14, counter_top_y + 2))
                for _ in range(5):
                    steam_puffs.append(SteamPuff(270, counter_top_y - 32, COCOA_CREAM))
            elif 320 <= mx <= 660 and counter_top_y - 35 <= my <= counter_top_y + 22 and len(pastries) < 16:
                pastries.append(VoxelPastry(mx, counter_top_y + 2, random.choice(PASTRY_TYPES)))
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_n:
                cycle.auto = not cycle.auto
            elif event.key == pygame.K_j:
                cycle.set_morning_gold()
            elif event.key == pygame.K_g:
                for pl in planters:
                    pl.water(droplets, hearts)
            elif event.key == pygame.K_t:
                for tb in tables:
                    tb.place_treat(random.choice(PASTRY_TYPES))
                    hearts.append(PixelHeart(tb.x, tb.y - 26))
            elif event.key == pygame.K_l:
                pastel_lights = not pastel_lights
            elif event.key == pygame.K_k:
                cuckoo.chime()
            elif event.key == pygame.K_v:
                showcase.trigger_glow()
                if len(pastries) < 16:
                    pastries.append(VoxelPastry(random.choice([346, 638]), counter_top_y + 2, random.choice(PASTRY_TYPES)))
            elif event.key == pygame.K_m:
                total_coins += 5
                register.trigger_pop(coins, count=4)
            elif event.key == pygame.K_w:
                rain_on = not rain_on
            elif event.key == pygame.K_d and len(puppies) < 4:
                puppies.append(VoxelPuppy(random.uniform(320, 680), random.uniform(floor_top_y + 45, HEIGHT - 45)))
            elif event.key == pygame.K_s:
                sleepy_cat.pet(hearts)
            elif event.key == pygame.K_h and len(cocoa_cups) < 5:
                cocoa_cups.append((296 + len(cocoa_cups) * 14, counter_top_y + 2))
                for _ in range(6):
                    steam_puffs.append(SteamPuff(270, counter_top_y - 32, COCOA_CREAM))
            elif event.key == pygame.K_c and len(customers) < 7:
                cx = random.uniform(walk_bounds[0] + 40, walk_bounds[2] - 40)
                cy = random.uniform(walk_bounds[1] + 10, walk_bounds[3] - 10)
                customers.append(VoxelCustomer(cx, cy, random.choice(CUSTOMER_STYLES)))
            elif event.key == pygame.K_p:
                for px in (346, 638):
                    if len(pastries) < 16:
                        pastries.append(VoxelPastry(px + random.randint(-10, 10), counter_top_y + 2, random.choice(PASTRY_TYPES)))
            elif event.key == pygame.K_r:
                pastries = [
                    VoxelPastry(346, counter_top_y + 2, PASTRY_TYPES[0]),
                    VoxelPastry(638, counter_top_y + 2, PASTRY_TYPES[1]),
                ]
                for idx, tb in enumerate(tables):
                    tb.place_treat(PASTRY_TYPES[idx * 2 % len(PASTRY_TYPES)])
                cocoa_cups = [(296, counter_top_y + 2)]
                customers = [
                    VoxelCustomer(360, floor_top_y + 52, CUSTOMER_STYLES[0]),
                    VoxelCustomer(610, floor_top_y + 82, CUSTOMER_STYLES[1]),
                ]
                puppies = [VoxelPuppy(500, floor_top_y + 92)]
                cycle.phase = 0.46
                cycle.auto = True
                rain_on = True
                pastel_lights = False
                total_coins = 0
                droplets.clear()
                coins.clear()
                hearts.clear()
                zzz_notes.clear()

    steam_timer += 1
    if steam_timer >= 24:
        steam_timer = 0
        steam_puffs.append(SteamPuff(161 + random.randint(-14, 14), 250))
        steam_puffs.append(SteamPuff(270 + random.randint(-4, 4), counter_top_y - 30, COCOA_CREAM))
        for tb in tables:
            steam_puffs.append(SteamPuff(tb.x - 18, tb.y - 24, COCOA_CREAM))

    if rain_on:
        for drop in rain_drops:
            drop.update()

    cycle.update()
    for pl in planters:
        pl.update()

    cuckoo.update()
    showcase.update()
    register.update()
    sleepy_cat.update(zzz_notes)

    for sp in steam_puffs[:]:
        sp.update()
        if sp.life <= 0:
            steam_puffs.remove(sp)

    for dr in droplets[:]:
        dr.update()
        if dr.life <= 0:
            droplets.remove(dr)

    for co in coins[:]:
        co.update()
        if co.life <= 0:
            coins.remove(co)

    for zn in zzz_notes[:]:
        zn.update()
        if zn.life <= 0:
            zzz_notes.remove(zn)

    for cu in customers:
        total_coins += cu.update(pastries, tables, hearts, register, coins, walk_bounds)

    for pu in puppies:
        pu.update(hearts, walk_bounds)

    for h in hearts[:]:
        h.update()
        if h.life <= 0:
            hearts.remove(h)

    ticks = pygame.time.get_ticks()
    draw_bakery_scene(
        screen,
        cycle,
        counter_top_y,
        floor_top_y,
        cocoa_cups,
        showcase,
        register,
        cuckoo,
        candles,
        tables,
        planters,
        win_rect,
        rain_drops,
        rain_on,
        pastel_lights,
        ticks,
    )

    for sp in steam_puffs:
        sp.draw(screen)

    for pa in pastries:
        pa.draw(screen, ticks)

    sleepy_cat.draw(screen)

    for pu in puppies:
        pu.draw(screen)

    for cu in sorted(customers, key=lambda item: item.y):
        cu.draw(screen)

    for dr in droplets:
        dr.draw(screen)

    for co in coins:
        co.draw(screen)

    for zn in zzz_notes:
        zn.draw(screen)

    for h in hearts:
        h.draw(screen)

    # Voile lumineux doux sur la scène selon le moment de la journée
    tint_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    tint_surf.fill(cycle.get_overlay_tint())
    screen.blit(tint_surf, (0, 0))

    mode_label = "AUTO" if cycle.auto else "FIXE"
    title_txt = font_medium.render("VOXEL COZY BAKERY — CYCLE JOUR / NUIT", True, TEXT_COLOR)
    screen.blit(title_txt, (WIDTH // 2 - title_txt.get_width() // 2, 12))

    stats_txt = font_small.render(
        f"Pièces : {total_coins} | Moment : {cycle.get_label()} ({mode_label}) | Clients : {len(customers)}",
        True,
        COIN_GOLD,
    )
    screen.blit(stats_txt, (40, 42))

    inst_txt = font_small.render("J : Matin doré | N : Auto/Fixe | G : Arroser | T : Tables | M : Pourboire | R : Reset", True, GRAY)
    screen.blit(inst_txt, (WIDTH - inst_txt.get_width() - 40, 42))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()