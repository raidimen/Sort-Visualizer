import pygame
import settings

class DrawInfo:
    def __init__(self, width, height, lst):
        self.width = width
        self.height = height
        self.window = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Sorting Visualizer Pro")
        self.set_list(lst)

    def set_list(self, lst):
        self.lst = lst
        self.min_val = min(lst)
        self.max_val = max(lst)
        self.block_width = max(1, round((self.width - settings.SIDE_PAD * 2) / len(lst)))
        drawing_area_height = self.height - settings.TOP_PAD
        val_range = self.max_val - self.min_val + 1
        if val_range == 0: val_range = 1
        self.block_height_unit = int((drawing_area_height - 20) / val_range)
        if self.block_height_unit == 0: self.block_height_unit = 1

def draw_window(draw_info, algo_name, ascending, ui_elements, color_positions={}, operations_count=0):
    C = settings.COLORS
    draw_info.window.fill(C['BG'])
    pygame.draw.rect(draw_info.window, C['PANEL'], (0, 0, draw_info.width, settings.TOP_PAD))
    pygame.draw.line(draw_info.window, C['LINE'], (0, settings.TOP_PAD), (draw_info.width, settings.TOP_PAD), 2)
    title_text = f"{algo_name} | {'Ascending' if ascending else 'Descending'}"
    title_surf = settings.TITLE_FONT.render(title_text, True, C['COL_DEFAULT'])
    draw_info.window.blit(title_surf, (20, 15))
    op_text = f"Operations: {operations_count}"
    timer_surf = settings.TIMER_FONT.render(op_text, True, C['TEXT_MAIN'])
    draw_info.window.blit(timer_surf, (draw_info.width - timer_surf.get_width() - 30, 15))
    for element in ui_elements:
        element.draw(draw_info.window)
    draw_list(draw_info, color_positions)
    pygame.display.update()

def draw_list(draw_info, color_positions={}):
    lst = draw_info.lst
    total_width = len(lst) * draw_info.block_width
    start_x = (draw_info.width - total_width) // 2
    C = settings.COLORS
    for i, val in enumerate(lst):
        x = start_x + i * draw_info.block_width
        column_height = (val - draw_info.min_val) * draw_info.block_height_unit
        y = draw_info.height - column_height
        grad_colors = C['COL_GRADIENT']
        color = grad_colors[i % len(grad_colors)]
        if i in color_positions:
            color = color_positions[i]
        pygame.draw.rect(draw_info.window, color, (x, y, draw_info.block_width, column_height))