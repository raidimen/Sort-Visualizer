import settings

def get_col(key):
    return settings.COLORS[key]

def bubble_sort(draw_info, ascending=True):
    lst = draw_info.lst
    for i in range(len(lst) - 1):
        for j in range(len(lst) - 1 - i):
            yield {j: get_col('COL_COMPARE'), j + 1: get_col('COL_COMPARE')}
            if (lst[j] > lst[j + 1] and ascending) or (lst[j] < lst[j + 1] and not ascending):
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
                draw_info.lst = lst
                yield {j: get_col('COL_SWAP'), j + 1: get_col('COL_SWAP')}
    return lst

def insertion_sort(draw_info, ascending=True):
    lst = draw_info.lst
    for i in range(1, len(lst)):
        current = lst[i]
        while True:
            ascending_sort = i > 0 and lst[i - 1] > current and ascending
            descending_sort = i > 0 and lst[i - 1] < current and not ascending
            if not ascending_sort and not descending_sort:
                break
            lst[i] = lst[i - 1]
            i -= 1
            lst[i] = current
            draw_info.lst = lst
            yield {i: get_col('COL_SWAP'), i + 1: get_col('COL_COMPARE')}
    return lst

def selection_sort(draw_info, ascending=True):
    lst = draw_info.lst
    for i in range(len(lst)):
        min_idx = i
        for j in range(i + 1, len(lst)):
            yield {j: get_col('COL_COMPARE'), min_idx: get_col('COL_AUX')}
            if (lst[j] < lst[min_idx] and ascending) or (lst[j] > lst[min_idx] and not ascending):
                min_idx = j
        lst[i], lst[min_idx] = lst[min_idx], lst[i]
        draw_info.lst = lst
        yield {i: get_col('COL_SORTED'), min_idx: get_col('COL_SWAP')}
    return lst

def merge_sort(draw_info, ascending=True):
    yield from merge_sort_recursive(draw_info.lst, 0, len(draw_info.lst) - 1, draw_info, ascending)

def merge_sort_recursive(lst, left, right, draw_info, ascending):
    if left < right:
        mid = (left + right) // 2
        yield from merge_sort_recursive(lst, left, mid, draw_info, ascending)
        yield from merge_sort_recursive(lst, mid + 1, right, draw_info, ascending)
        yield from merge(lst, left, mid, right, draw_info, ascending)

def merge(lst, left, mid, right, draw_info, ascending):
    temp = []
    i = left
    j = mid + 1
    while i <= mid and j <= right:
        yield {i: get_col('COL_COMPARE'), j: get_col('COL_COMPARE')}
        if (lst[i] <= lst[j] and ascending) or (lst[i] >= lst[j] and not ascending):
            temp.append(lst[i]); i += 1
        else:
            temp.append(lst[j]); j += 1
    while i <= mid: temp.append(lst[i]); i += 1
    while j <= right: temp.append(lst[j]); j += 1

    for idx, val in enumerate(temp):
        lst[left + idx] = val
        draw_info.lst = lst
        yield {left + idx: get_col('COL_SORTED')}

def quick_sort(draw_info, ascending=True):
    yield from quick_sort_recursive(draw_info.lst, 0, len(draw_info.lst) - 1, draw_info, ascending)

def quick_sort_recursive(lst, low, high, draw_info, ascending):
    if low < high:
        pivot_index = yield from partition(lst, low, high, draw_info, ascending)
        yield from quick_sort_recursive(lst, low, pivot_index - 1, draw_info, ascending)
        yield from quick_sort_recursive(lst, pivot_index + 1, high, draw_info, ascending)

def partition(lst, low, high, draw_info, ascending):
    pivot = lst[high]
    i = low - 1
    for j in range(low, high):
        yield {j: get_col('COL_COMPARE'), high: get_col('COL_AUX'), i: get_col('COL_SORTED')}
        if (lst[j] < pivot and ascending) or (lst[j] > pivot and not ascending):
            i += 1
            lst[i], lst[j] = lst[j], lst[i]
            draw_info.lst = lst
            yield {i: get_col('COL_SWAP'), j: get_col('COL_SWAP')}
    lst[i + 1], lst[high] = lst[high], lst[i + 1]
    draw_info.lst = lst
    yield {i + 1: get_col('COL_SWAP'), high: get_col('COL_COMPARE')}
    return i + 1

def heap_sort(draw_info, ascending=True):
    n = len(draw_info.lst)
    lst = draw_info.lst
    for i in range(n // 2 - 1, -1, -1):
        yield from heapify(lst, n, i, draw_info, ascending)
    for i in range(n - 1, 0, -1):
        lst[i], lst[0] = lst[0], lst[i]
        draw_info.lst = lst
        yield {i: get_col('COL_SORTED'), 0: get_col('COL_COMPARE')}
        yield from heapify(lst, i, 0, draw_info, ascending)

def heapify(lst, n, i, draw_info, ascending):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    yield {i: get_col('COL_COMPARE'), left: get_col('COL_AUX') if left < n else i, right: get_col('COL_AUX') if right < n else i}

    if left < n and ((lst[left] > lst[largest] and ascending) or (lst[left] < lst[largest] and not ascending)):
        largest = left
    if right < n and ((lst[right] > lst[largest] and ascending) or (lst[right] < lst[largest] and not ascending)):
        largest = right
    if largest != i:
        lst[i], lst[largest] = lst[largest], lst[i]
        draw_info.lst = lst
        yield {i: get_col('COL_SWAP'), largest: get_col('COL_SWAP')}
        yield from heapify(lst, n, largest, draw_info, ascending)

def shell_sort(draw_info, ascending=True):
    lst = draw_info.lst
    n = len(lst)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = lst[i]
            j = i
            yield {j: get_col('COL_COMPARE'), j - gap: get_col('COL_AUX')}
            while j >= gap and ((lst[j - gap] > temp and ascending) or (lst[j - gap] < temp and not ascending)):
                lst[j] = lst[j - gap]
                j -= gap
                lst[j] = temp
                draw_info.lst = lst
                yield {j: get_col('COL_SWAP'), j + gap: get_col('COL_SWAP')}
            lst[j] = temp
        gap //= 2
    return lst

def cocktail_sort(draw_info, ascending=True):
    lst = draw_info.lst
    n = len(lst)
    swapped = True
    start, end = 0, n - 1
    while swapped:
        swapped = False
        for i in range(start, end):
            yield {i: get_col('COL_COMPARE'), i+1: get_col('COL_COMPARE')}
            if (lst[i] > lst[i + 1] and ascending) or (lst[i] < lst[i + 1] and not ascending):
                lst[i], lst[i + 1] = lst[i + 1], lst[i]
                draw_info.lst = lst
                swapped = True
                yield {i: get_col('COL_SWAP'), i+1: get_col('COL_SWAP')}
        if not swapped: break
        swapped = False
        end -= 1
        for i in range(end - 1, start - 1, -1):
            yield {i: get_col('COL_COMPARE'), i+1: get_col('COL_COMPARE')}
            if (lst[i] > lst[i + 1] and ascending) or (lst[i] < lst[i + 1] and not ascending):
                lst[i], lst[i + 1] = lst[i + 1], lst[i]
                draw_info.lst = lst
                swapped = True
                yield {i: get_col('COL_SWAP'), i+1: get_col('COL_SWAP')}
        start += 1
    return lst

def comb_sort(draw_info, ascending=True):
    lst = draw_info.lst
    gap = len(lst)
    shrink = 1.3
    sorted_ = False
    while not sorted_:
        gap = int(gap / shrink)
        if gap <= 1:
            gap = 1
            sorted_ = True
        i = 0
        while i + gap < len(lst):
            yield {i: get_col('COL_COMPARE'), i + gap: get_col('COL_COMPARE')}
            if (lst[i] > lst[i + gap] and ascending) or (lst[i] < lst[i + gap] and not ascending):
                lst[i], lst[i + gap] = lst[i + gap], lst[i]
                draw_info.lst = lst
                sorted_ = False
                yield {i: get_col('COL_SWAP'), i + gap: get_col('COL_SWAP')}
            i += 1
    return lst

def gnome_sort(draw_info, ascending=True):
    lst = draw_info.lst
    index = 0
    n = len(lst)
    while index < n:
        if index == 0:
            index += 1
        yield {index: get_col('COL_COMPARE'), index - 1: get_col('COL_COMPARE')}
        condition = (lst[index] >= lst[index - 1] if ascending else lst[index] <= lst[index - 1])
        if condition:
            index += 1
        else:
            lst[index], lst[index - 1] = lst[index - 1], lst[index]
            draw_info.lst = lst
            yield {index: get_col('COL_SWAP'), index - 1: get_col('COL_SWAP')}
            index -= 1
    return lst

def cycle_sort(draw_info, ascending=True):
    lst = draw_info.lst
    writes = 0
    for cycle_start in range(0, len(lst) - 1):
        item = lst[cycle_start]
        pos = cycle_start
        for i in range(cycle_start + 1, len(lst)):
            yield {i: get_col('COL_COMPARE'), cycle_start: get_col('COL_AUX')}
            if (lst[i] < item and ascending) or (lst[i] > item and not ascending):
                pos += 1
        if pos == cycle_start:
            continue
        while item == lst[pos]:
            pos += 1
        lst[pos], item = item, lst[pos]
        writes += 1
        draw_info.lst = lst
        yield {pos: get_col('COL_SWAP'), cycle_start: get_col('COL_AUX')}
        while pos != cycle_start:
            pos = cycle_start
            for i in range(cycle_start + 1, len(lst)):
                yield {i: get_col('COL_COMPARE'), cycle_start: get_col('COL_AUX')}
                if (lst[i] < item and ascending) or (lst[i] > item and not ascending):
                    pos += 1
            while item == lst[pos]:
                pos += 1
            lst[pos], item = item, lst[pos]
            writes += 1
            draw_info.lst = lst
            yield {pos: get_col('COL_SWAP'), cycle_start: get_col('COL_AUX')}
    return lst

def pancake_sort(draw_info, ascending=True):
    lst = draw_info.lst
    n = len(lst)
    curr_size = n
    while curr_size > 1:
        mi = 0
        for i in range(curr_size):
            yield {i: get_col('COL_COMPARE'), mi: get_col('COL_AUX')}
            if (lst[i] > lst[mi] and ascending) or (lst[i] < lst[mi] and not ascending):
                mi = i
        if mi != curr_size - 1:
            start = 0
            end = mi
            while start < end:
                lst[start], lst[end] = lst[end], lst[start]
                start += 1
                end -= 1
                draw_info.lst = lst
                yield {start: get_col('COL_SWAP'), end: get_col('COL_SWAP')}
            start = 0
            end = curr_size - 1
            while start < end:
                lst[start], lst[end] = lst[end], lst[start]
                start += 1
                end -= 1
                draw_info.lst = lst
                yield {start: get_col('COL_SWAP'), end: get_col('COL_SWAP')}
        curr_size -= 1
    return lst