# =================== game_menu.py ===================
# -*- coding: utf-8 -*-
import sys
import os
import pygame as pg
FONT_PATH = os.path.join(os.path.dirname(__file__), "font", "Roboto-Regular.ttf")
class GameMenu:
    # ----- Màu sắc -----
    COLOR_BG   = (18, 18, 18)
    COLOR_BTN  = (0, 0, 0, 170)     # nền nút trong suốt nhẹ (RGBA)
    COLOR_HOV  = (0, 0, 0, 210)     # hover đậm hơn
    COLOR_TXT  = (235, 235, 235)
    COLOR_ACC  = (120, 180, 255)

    # ----- Bố cục nút: cột bên phải -----
    BTN_W = 420
    BTN_H = 80
    BTN_GAP = 24
    BTN_COL_X_RATIO = 0.73  # cột nút phía phải (0..1)

    class Button:
        def __init__(self, rect, text, font):
            self.rect = pg.Rect(rect)
            self.text = text
            self.font = font

        def draw(self, surf, hover_rgba, normal_rgba, text_color):
            is_hover = self.rect.collidepoint(pg.mouse.get_pos())
            rgba = hover_rgba if is_hover else normal_rgba
            # vẽ nền trong suốt
            btn_surface = pg.Surface(self.rect.size, pg.SRCALPHA)
            pg.draw.rect(btn_surface, rgba, btn_surface.get_rect(), border_radius=16)
            # đổ bóng nhẹ
            shadow = pg.Surface(self.rect.size, pg.SRCALPHA)
            pg.draw.rect(shadow, (0,0,0,100), shadow.get_rect(), border_radius=16)
            surf.blit(shadow, (self.rect.x+2, self.rect.y+4))
            surf.blit(btn_surface, self.rect.topleft)

            label = self.font.render(self.text, True, text_color)
            surf.blit(label, label.get_rect(center=self.rect.center))
            return is_hover

        def clicked(self, event):
            return (event.type == pg.MOUSEBUTTONDOWN and event.button == 1 and self.rect.collidepoint(event.pos))

    def __init__(self, display, fpsclock, title="Clash of Strategy — Menu",
                 about_text=None, howto_text=None):
        self.display = display
        self.fpsclock = fpsclock
        self.title = title

        # ==== Load background dùng cho cả Menu & Panel ====
        self.bg_image = None
        try:
            path = "./img/background2.png"
            if os.path.exists(path):
                img = pg.image.load(path).convert()
                self.bg_image = pg.transform.scale(img, display.get_size())
            else:
                print("⚠ Không tìm thấy background:", path)
        except Exception as e:
            print("⚠ Không thể load ảnh background:", e)

        # ==== Nội dung ====
        self.about_text = about_text or (
            "GIỚI THIỆU TRÒ CHƠI\n"
            "\n"
            "Chào mừng bạn đến với Clash of Strategy — tựa game đòi hỏi tư duy chiến thuật, "
            "nơi mỗi quyết định đều ảnh hưởng trực tiếp đến chiến thắng.\n"
            "\n"
            "Trò chơi yêu cầu người chơi lựa chọn cách đặt quân hợp lý dựa trên đặc điểm và sức mạnh "
            "của từng loại lính, nhằm tối đa hóa sát thương và giảm thiểu thiệt hại trước hệ thống "
            "phòng thủ của địch.\n"
            "\n"
            "Bạn GIÀNH CHIẾN THẮNG khi phá hủy toàn bộ công trình phòng thủ của đối phương.\n"
            "Bạn THẤT BẠI nếu đã dùng hết ngân sách nhưng vẫn chưa phá được các trụ địch.\n"
            "\n"
            "Hãy lập kế hoạch cẩn thận, tính toán thời điểm ra quân và phát huy chiến thuật cá nhân.\n"
            "\n"
            "THÔNG SỐ QUÂN LÍNH\n"
            "\n"
            "• WIZARD — Pháp sư tấn công phép thuật tầm xa\n"
            "  Tốc độ: 20 | Sát thương: 30 | Máu: 1000 | Giá: 250 vàng\n"
            "\n"
            "• GOLEM — Khổng lồ đá, khả năng chống chịu mạnh\n"
            "  Tốc độ: 10 | Sát thương: 15 | Máu: 3000 | Giá: 400 vàng\n"
            "\n"
            "• SCOUT — Trinh sát nhanh nhẹn, phù hợp phá công trình nhỏ\n"
            "  Tốc độ: 30 | Sát thương: 20 | Máu: 800  | Giá: 200 vàng\n"
            "\n"
            "• CRAZY — Chiến binh liều lĩnh, sát thương cao nhưng máu thấp\n"
            "  Tốc độ: 25 | Sát thương: 50 | Máu: 700  | Giá: 300 vàng\n"
            "\n"
            "Hãy tận dụng sức mạnh riêng của từng tướng để tạo nên đội hình bất khả chiến bại!"
        )

        self.howto_text = howto_text or (
             "Bạn sẽ được cho 1 lượng vàng nhất định và bạn sẽ dùng nó để mua các quân lính \n"
            "- Phím 1/2/3/4 để chọn loại quân.\n"
                "1:wizard \n"
                "2:golem \n"
                "3:scout \n"
                "4:crazy \n"
            "- Click vào vùng ngoài tường để thả quân.\n"
            "- Quân sẽ di chuyển theo path; hết path sẽ chuyển sang Attack.\n"
            "- Danger zones (def1/2/3) trừ máu theo armor.\n"
        )

        # ==== Fonts (ưu tiên Arial hỗ trợ tiếng Việt) ====
        try:
           # Ưu tiên font có hỗ trợ tiếng Việt
            self.title_font = pg.font.Font(FONT_PATH, 64)
            self.btn_font   = pg.font.Font(FONT_PATH, 38)
            self.hint_font  = pg.font.Font(FONT_PATH, 22)
            self.body_font  = pg.font.Font(FONT_PATH, 28)

        except Exception as e:
            self.title_font = pg.font.SysFont("arial", 64, bold=True)
            self.btn_font   = pg.font.SysFont("arial", 38, bold=True)
            self.hint_font  = pg.font.SysFont("arial", 22)
            self.body_font  = pg.font.SysFont("arial", 28)

        # ==== Buttons layout (cột bên phải) ====
        W, H = self.display.get_size()
        bw, bh, gap = self.BTN_W, self.BTN_H, self.BTN_GAP
        col_x = int(W * self.BTN_COL_X_RATIO) - bw // 2
        start_y = H//2 - (bh*4 + gap*3)//2  # căn giữa theo chiều dọc

        self.buttons = {
            "Start"    : self.Button((col_x, start_y + (bh+gap)*0, bw, bh), "Start", self.btn_font),
            "About"    : self.Button((col_x, start_y + (bh+gap)*1, bw, bh), "About", self.btn_font),
            "HowToPlay": self.Button((col_x, start_y + (bh+gap)*2, bw, bh), "How to play", self.btn_font),
            "Exit"     : self.Button((col_x, start_y + (bh+gap)*3, bw, bh), "Exit", self.btn_font),
        }

    # ---------- API công khai ----------
    def show(self):
        """Hiện menu cho đến khi người dùng Start hoặc Quit. Trả về: 'start' hoặc 'quit'"""
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return "quit"
                if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    return "quit"

                if self.buttons["Start"].clicked(event):
                    return "start"
                if self.buttons["About"].clicked(event):
                    self._panel_screen("About", self.about_text)
                if self.buttons["HowToPlay"].clicked(event):
                    self._panel_screen("How to Play", self.howto_text)
                if self.buttons["Exit"].clicked(event):
                    return "quit"

            self._draw_menu()
            pg.display.flip()
            self.fpsclock.tick(60)

    # ---------- Helpers nội bộ ----------
    def _blit_background(self, alpha=0):
        """Vẽ background + overlay mờ (alpha 0..255)."""
        if self.bg_image:
            if self.bg_image.get_size() != self.display.get_size():
                self.bg_image = pg.transform.scale(self.bg_image, self.display.get_size())
            self.display.blit(self.bg_image, (0, 0))
            if alpha > 0:
                overlay = pg.Surface(self.display.get_size(), pg.SRCALPHA)
                overlay.fill((0, 0, 0, alpha))
                self.display.blit(overlay, (0, 0))
        else:
            self.display.fill(self.COLOR_BG)

    def _draw_menu(self):
        W, H = self.display.get_size()
        # nền + phủ mờ nhẹ để nút/tiêu đề nổi bật
        self._blit_background(alpha=90)

        # Tiêu đề trên cùng (trái hoặc giữa tuỳ bạn thích)
        title_surf = self.title_font.render(self.title, True, self.COLOR_ACC)
        self.display.blit(title_surf, title_surf.get_rect(center=(W//2, H//2 - 260)))

        # Cột nút bên phải
        for b in self.buttons.values():
            b.draw(self.display, self.COLOR_HOV, self.COLOR_BTN, self.COLOR_TXT)

        # Hint
        hint = self.hint_font.render("ESC để thoát nhanh", True, (220, 220, 220))
        self.display.blit(hint, (16, H - 28))

    def _panel_screen(self, title, body):
        W, H = self.display.get_size()
        font_title = pg.font.SysFont("arial", 54, bold=True) if pg.font else self.title_font
        font_body  = self.body_font
        back_btn   = self.Button((W//2 - 80, H - 90, 160, 48), "Back (Esc)", self.btn_font)

        # Panel rect
        panel_w, panel_h = int(W*0.82), int(H*0.76)
        panel = pg.Rect(0, 0, panel_w, panel_h)
        panel.center = (W//2, H//2)

        # Pre-wrap text
        lines = self._wrap_text(body, font_body, panel_w - 48)

        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit(); sys.exit()
                if event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                    return
                if back_btn.clicked(event):
                    return

            # Nền + overlay đậm hơn trong panel
            self._blit_background(alpha=150)

            # Panel
            pg.draw.rect(self.display, (28,28,28), panel, border_radius=18)
            pg.draw.rect(self.display, (70,70,70), panel, width=2, border_radius=18)

            title_surf = font_title.render(title, True, self.COLOR_ACC)
            self.display.blit(title_surf, (panel.x + 24, panel.y + 20))

            y = panel.y + 90
            for line in lines:
                self.display.blit(font_body.render(line, True, self.COLOR_TXT), (panel.x + 24, y))
                y += 32

            back_btn.draw(self.display, (0,0,0,210), (0,0,0,170), self.COLOR_TXT)
            pg.display.flip()
            self.fpsclock.tick(60)

    @staticmethod
    def _wrap_text(text, font, max_width):
        lines = []
        for paragraph in text.split("\n"):
            words = paragraph.split(" ")
            cur = ""
            for w in words:
                test = (cur + " " + w).strip()
                if font.size(test)[0] <= max_width:
                    cur = test
                else:
                    if cur:
                        lines.append(cur)
                    cur = w
            if cur:
                lines.append(cur)
        return lines
    
  

# =================== /game_menu.py ===================
