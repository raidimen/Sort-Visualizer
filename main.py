import pygame
import random
import settings
from ui import Button, Slider
from draw import DrawInfo, draw_window
from algorithms import *

def generate_starting_list(n, min_val, max_val):
    return [random.randint(min_val, max_val) for _ in range(n)]

def main():
    run = True
    clock = pygame.time.Clock()

    n_elements = settings.N
    lst = generate_starting_list(n_elements, settings.MIN_VAL, settings.MAX_VAL)
    draw_info = DrawInfo(settings.WIDTH, settings.HEIGHT, lst)

    sorting = False
    ascending = True

    sorting_algorithm = bubble_sort
    sorting_algo_name = "Bubble Sort"
    sorting_algorithm_generator = None
    operations = 0

    algo_btns = []
    algo_names = [
        ("Bubble", bubble_sort), ("Insertion", insertion_sort),
        ("Selection", selection_sort), ("Merge", merge_sort),
        ("Quick", quick_sort), ("Heap", heap_sort),
        ("Shell", shell_sort), ("Cocktail", cocktail_sort),
        ("Comb", comb_sort), ("Gnome", gnome_sort),
        ("Cycle", cycle_sort), ("Pancake", pancake_sort)
    ]

    btn_w, btn_h = 85, 30
    start_x, start_y = 20, 50
    margin_x, margin_y = 8, 8

    for i, (name, func) in enumerate(algo_names):
        row = i // 6
        col = i % 6
        x = start_x + col * (btn_w + margin_x)
        y = start_y + row * (btn_h + margin_y)
        btn = Button(x, y, btn_w, btn_h, name, onclick_func=func)
        if name == "Bubble": btn.selected = True
        algo_btns.append(btn)

    ctrl_x = settings.WIDTH - 240
    btn_start = Button(ctrl_x, 50, 100, 35, "Start", custom_color_bg=(0, 150, 0))
    btn_pause = Button(ctrl_x + 110, 50, 100, 35, "Pause", custom_color_bg=(200, 150, 0))
    btn_reset = Button(ctrl_x, 95, 100, 35, "Reset")
    btn_exit = Button(ctrl_x + 110, 95, 100, 35, "Exit", custom_color_bg=(180, 50, 50))

    btn_asc = Button(start_x, 140, 100, 30, "Ascending")
    btn_asc.selected = True
    btn_desc = Button(start_x + 110, 140, 100, 30, "Descending")
    btn_theme = Button(start_x + 240, 140, 120, 30, "Toggle Theme")

    speed_slider = Slider(ctrl_x + 60, 155, 140, 1, 120, 60, label="Speed")
    size_slider = Slider(ctrl_x + 60, 190, 140, 10, 250, 100, label="Size")

    ui_elements = algo_btns + [btn_start, btn_pause, btn_reset, btn_exit, btn_asc, btn_desc, btn_theme, speed_slider, size_slider]
    is_dark_theme = True

    while run:
        current_fps = int(speed_slider.val)
        clock.tick(current_fps)

        if sorting:
            try:
                color_positions = next(sorting_algorithm_generator)
                operations += 1
                draw_window(draw_info, sorting_algo_name, ascending, ui_elements, color_positions, operations)
            except StopIteration:
                sorting = False
        else:
            draw_window(draw_info, sorting_algo_name, ascending, ui_elements, {}, operations)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            speed_slider.handle_event(event)
            if size_slider.handle_event(event):
                new_n = int(size_slider.val)
                if new_n != n_elements:
                    n_elements = new_n
                    lst = generate_starting_list(n_elements, settings.MIN_VAL, settings.MAX_VAL)
                    draw_info.set_list(lst)
                    sorting = False
                    sorting_algorithm_generator = None
                    operations = 0

            mouse_pos = pygame.mouse.get_pos()
            for btn in ui_elements:
                if isinstance(btn, Button):
                    btn.check_hover(mouse_pos)

            if event.type == pygame.MOUSEBUTTONDOWN:
                for btn in algo_btns:
                    if btn.is_clicked(event):
                        for b in algo_btns: b.selected = False
                        btn.selected = True
                        sorting_algorithm = btn.onclick_func
                        sorting_algo_name = f"{btn.text} Sort"
                        sorting = False
                        operations = 0

                if btn_start.is_clicked(event):
                    if not sorting:
                        sorting = True
                        if sorting_algorithm_generator is None:
                            sorting_algorithm_generator = sorting_algorithm(draw_info, ascending)
                            operations = 0

                if btn_pause.is_clicked(event):
                    sorting = False

                if btn_reset.is_clicked(event):
                    lst = generate_starting_list(n_elements, settings.MIN_VAL, settings.MAX_VAL)
                    draw_info.set_list(lst)
                    sorting = False
                    sorting_algorithm_generator = None
                    operations = 0

                if btn_exit.is_clicked(event):
                    run = False

                if btn_theme.is_clicked(event):
                    is_dark_theme = not is_dark_theme
                    settings.switch_theme(is_dark_theme)

                if btn_asc.is_clicked(event):
                    ascending = True
                    btn_asc.selected = True
                    btn_desc.selected = False
                    if not sorting:
                        sorting_algorithm_generator = None
                        operations = 0

                if btn_desc.is_clicked(event):
                    ascending = False
                    btn_desc.selected = True
                    btn_asc.selected = False
                    if not sorting:
                        sorting_algorithm_generator = None
                        operations = 0

    pygame.quit()

if __name__ == "__main__":
    main()