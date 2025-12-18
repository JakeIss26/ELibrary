def bubble_sort(items, key):
    arr = items[:]
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):
            if key(arr[j]) > key(arr[j + 1]):
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def merge_sort(items, key):
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    return merge(left, right, key)


def merge(left, right, key):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(items, key):
    if len(items) <= 1:
        return items

    pivot = items[len(items) // 2]
    left = [x for x in items if key(x) < key(pivot)]
    middle = [x for x in items if key(x) == key(pivot)]
    right = [x for x in items if key(x) > key(pivot)]

    return quick_sort(left, key) + middle + quick_sort(right, key)
