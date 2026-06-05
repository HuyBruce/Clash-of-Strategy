import os
import sys

import pygame as pg


FONT_PATH = os.path.join(os.path.dirname(__file__), "font", "Roboto-Regular.ttf")


class GameMenu:
    BG = (18, 22, 28)
    PANEL = (16, 19, 24, 218)
    PANEL_BORDER = (87, 98, 112)
    TEXT = (242, 245, 248)
    MUTED = (182, 191, 201)
    ACCENT = (244, 178, 56)
    BUTTON = (38, 44, 52)
    BUTTON_HOVER = (58, 68, 80)
    BUTTON_BORDER = (120, 138, 158)
    DANGER = (190, 62, 62)
    DANGER_HOVER = (220, 78, 78)

    class Button:
        def __init__(self, rect, text, font, danger=False):
            self.rect = pg.Rect(rect)
            self.text = text
            self.font = font
            self.danger = danger

        def clicked(self, event):
            return (
                event.type == pg.MOUSEBUTTONDOWN
                and event.button == 1
                and self.rect.collidepoint(event.pos)
            )

        def draw(self, surf):
            hover = self.rect.collidepoint(pg.mouse.get_pos())
            bg = GameMenu.DANGER_HOVER if self.danger and hover else GameMenu.DANGER
            if not self.danger:
                bg = GameMenu.BUTTON_HOVER if hover else GameMenu.BUTTON

            shadow = self.rect.move(0, 4)
            pg.draw.rect(surf, (0, 0, 0, 90), shadow, border_radius=8)
            pg.draw.rect(surf, bg, self.rect, border_radius=8)
            pg.draw.rect(surf, GameMenu.BUTTON_BORDER, self.rect, width=2, border_radius=8)

            label = self.font.render(self.text, True, GameMenu.TEXT)
            surf.blit(label, label.get_rect(center=self.rect.center))

    def __init__(self, display, fpsclock, title="Clash of Strategy"):
        self.display = display
        self.fpsclock = fpsclock
        self.title = title
        self.bg_image = self._load_background()

        w, _ = self.display.get_size()
        self.title_font = self._font(52 if w < 1100 else 72, bold=True)
        self.subtitle_font = self._font(22 if w < 1100 else 28)
        self.btn_font = self._font(26 if w < 1100 else 34, bold=True)
        self.body_font = self._font(20 if w < 1100 else 25)
        self.small_font = self._font(17 if w < 1100 else 21)

        self._build_layout()

    def _font(self, size, bold=False):
        try:
            return pg.font.Font(FONT_PATH, size)
        except Exception:
            return pg.font.SysFont("arial", size, bold=bold)

    def _load_background(self):
        path = os.path.join(os.path.dirname(__file__), "img", "background2.png")
        if not os.path.exists(path):
            return None
        try:
            return pg.image.load(path).convert()
        except Exception:
            return None

    def _build_layout(self):
        w, h = self.display.get_size()
        margin = max(28, int(w * 0.05))
        btn_w = min(360, max(260, int(w * 0.33)))
        btn_h = 56 if w < 1100 else 64
        gap = 14 if w < 1100 else 18
        x = w - btn_w - margin
        y = h // 2 - (btn_h * 4 + gap * 3) // 2

        panel_w = max(360, x - margin * 2)
        panel_h = min(560, h - 150)
        self.left_panel = pg.Rect(margin, 96, panel_w, panel_h)
        self.buttons = {
            "start": self.Button((x, y, btn_w, btn_h), "Start Game", self.btn_font),
            "how": self.Button((x, y + (btn_h + gap), btn_w, btn_h), "How To Play", self.btn_font),
            "about": self.Button((x, y + (btn_h + gap) * 2, btn_w, btn_h), "About", self.btn_font),
            "exit": self.Button((x, y + (btn_h + gap) * 3, btn_w, btn_h), "Exit", self.btn_font, danger=True),
        }

    def show(self):
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return "quit"
                if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    return "quit"
                if self.buttons["start"].clicked(event):
                    return "start"
                if self.buttons["how"].clicked(event):
                    self._panel_screen("How To Play", self._how_to_play_lines())
                if self.buttons["about"].clicked(event):
                    self._panel_screen("About", self._about_lines())
                if self.buttons["exit"].clicked(event):
                    return "quit"

            self._draw_menu()
            pg.display.flip()
            self.fpsclock.tick(60)

    def _draw_menu(self):
        w, h = self.display.get_size()
        self._draw_background(150)

        pg.draw.rect(self.display, self.PANEL, self.left_panel, border_radius=8)
        pg.draw.rect(self.display, self.PANEL_BORDER, self.left_panel, width=2, border_radius=8)

        x = self.left_panel.x + 42
        y = self.left_panel.y + 58
        title = self.title_font.render(self.title, True, self.ACCENT)
        self.display.blit(title, (x, y))

        subtitle_text = "Build. Attack. Win." if w < 1100 else "Build an army. Break the defense. Win the base."
        subtitle = self.subtitle_font.render(subtitle_text, True, self.TEXT)
        self.display.blit(subtitle, (x, y + 92))

        lines = [
            "Controls:",
            "1 - Wizard     150 gold",
            "2 - Golem      300 gold",
            "3 - Scout      200 gold",
            "4 - Crazy      120 gold",
            "",
            "Click outside the wall to deploy selected troops.",
            "Destroy every tower to win.",
        ]
        self._draw_lines(lines, x, y + 180, self.body_font, self.MUTED, line_h=36)

        for button in self.buttons.values():
            button.draw(self.display)

        hint = self.small_font.render("Esc also exits", True, self.MUTED)
        self.display.blit(hint, (24, self.display.get_height() - 36))

    def _draw_background(self, alpha):
        if self.bg_image:
            bg = pg.transform.smoothscale(self.bg_image, self.display.get_size())
            self.display.blit(bg, (0, 0))
        else:
            self.display.fill(self.BG)

        overlay = pg.Surface(self.display.get_size(), pg.SRCALPHA)
        overlay.fill((0, 0, 0, alpha))
        self.display.blit(overlay, (0, 0))

    def _panel_screen(self, title, lines):
        w, h = self.display.get_size()
        panel = pg.Rect(0, 0, int(w * 0.7), int(h * 0.68))
        panel.center = (w // 2, h // 2)
        back_btn = self.Button((panel.centerx - 110, panel.bottom - 88, 220, 56), "Back", self.btn_font)

        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    return
                if back_btn.clicked(event):
                    return

            self._draw_background(175)
            pg.draw.rect(self.display, self.PANEL, panel, border_radius=8)
            pg.draw.rect(self.display, self.PANEL_BORDER, panel, width=2, border_radius=8)

            title_surf = self.title_font.render(title, True, self.ACCENT)
            self.display.blit(title_surf, (panel.x + 46, panel.y + 34))
            self._draw_lines(lines, panel.x + 52, panel.y + 138, self.body_font, self.TEXT, line_h=34)

            back_btn.draw(self.display)
            pg.display.flip()
            self.fpsclock.tick(60)

    def _draw_lines(self, lines, x, y, font, color, line_h):
        for line in lines:
            text = font.render(line, True, color)
            self.display.blit(text, (x, y))
            y += line_h

    @staticmethod
    def _how_to_play_lines():
        return [
            "Choose a unit with keys 1, 2, 3, or 4.",
            "Click a valid outer cell to deploy that unit.",
            "Each unit costs gold, so plan before spawning.",
            "Units find a path and attack the nearest tower.",
            "Destroy all towers to win the match.",
            "Use Esc or the Exit button to leave.",
        ]

    @staticmethod
    def _about_lines():
        return [
            "A small strategy game made with Python and Pygame.",
            "The goal is to test path finding and troop deployment.",
            "Wizard: ranged damage.",
            "Golem: high health.",
            "Scout: balanced and quick.",
            "Crazy: fast and cheap.",
        ]
