import pygame
import settings

class Button:
    def __init__(self, x, y, width, height, text, onclick_func=None, text_size=13, custom_color_bg=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.onclick_func = onclick_func
        self.custom_color_bg = custom_color_bg
        self.is_hovered = False
        self.selected = False
        self.font = pygame.font.Font(settings.FONT_NAME, text_size)

    def draw(self, screen):
        C = settings.COLORS
        if self.selected:
            bg_color = C['BTN_ACTIVE']
            text_color = C['BTN_TEXT_ACTIVE']
            border_color = C['BTN_ACTIVE']
        else:
            text_color = C['TEXT_MAIN']
            border_color = C['BTN_BORDER']
            if self.is_hovered:
                bg_color = C['BTN_HOVER']
            else:
                bg_color = self.custom_color_bg if self.custom_color_bg else C['BTN_BG']

        pygame.draw.rect(screen, bg_color, self.rect, border_radius=6)
        pygame.draw.rect(screen, border_color, self.rect, 1, border_radius=6)
        text_surf = self.font.render(self.text, True, text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def check_hover(self, mouse_pos):
        self.is_hovered = self.rect.collidepoint(mouse_pos)

    def is_clicked(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.is_hovered:
                return True
        return False

class Slider:
    def __init__(self, x, y, width, min_val, max_val, initial_val, label="Speed"):
        self.rect = pygame.Rect(x, y, width, 8)
        self.min_val = min_val
        self.max_val = max_val
        self.val = initial_val
        self.label = label
        self.dragging = False
        self.knob_radius = 7
        self.update_knob_pos()

    def update_knob_pos(self):
        ratio = (self.val - self.min_val) / (self.max_val - self.min_val)
        self.knob_x = self.rect.x + (self.rect.width * ratio)
        self.knob_y = self.rect.centery

    def draw(self, screen):
        C = settings.COLORS
        label_surf = settings.UI_FONT.render(f"{self.label}:", True, C['TEXT_SEC'])
        screen.blit(label_surf, (self.rect.x - 50, self.rect.y - 7))
        pygame.draw.rect(screen, C['SLIDER_BG'], self.rect, border_radius=4)
        fill_rect = pygame.Rect(self.rect.x, self.rect.y, self.knob_x - self.rect.x, self.rect.height)
        pygame.draw.rect(screen, C['SLIDER_FILL'], fill_rect, border_radius=4)
        pygame.draw.circle(screen, C['SLIDER_KNOB'], (int(self.knob_x), int(self.knob_y)), self.knob_radius)
        val_surf = settings.UI_FONT.render(f"{int(self.val)}", True, C['TEXT_MAIN'])
        screen.blit(val_surf, (self.rect.x + self.rect.width + 10, self.rect.y - 7))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            if self.rect.collidepoint(mouse_x, mouse_y) or \
                    ((mouse_x - self.knob_x)**2 + (mouse_y - self.knob_y)**2)**0.5 <= self.knob_radius * 2:
                self.dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                mouse_x = event.pos[0]
                mouse_x = max(self.rect.x, min(mouse_x, self.rect.right))
                ratio = (mouse_x - self.rect.x) / self.rect.width
                self.val = self.min_val + (ratio * (self.max_val - self.min_val))
                self.update_knob_pos()
                return True
        return False