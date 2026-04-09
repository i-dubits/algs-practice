

def lomuto_partition(arr, l, r):
    pivot_indx = l + (r - l) // 2
    pivot_value = arr[pivot_indx]

    arr[pivot_indx], arr[r] = arr[r], arr[pivot_indx]  # swap with the last element

    indx_boundary = l - 1
    for k in range(l, r):
        if arr[k] <= pivot_value:
            indx_boundary += 1
            arr[indx_boundary], arr[k] = arr[k], arr[indx_boundary]

    arr[indx_boundary + 1], arr[r] = arr[r], arr[indx_boundary + 1]
    return indx_boundary + 1

def kth_order_lomuto(arr, l, r, k_order):

    while l <= r:
        p = lomuto_partition(a, l, r)
        if k_order == p:
            return a[p]
        elif k_order < p:
            r = p - 1
        elif k_order > p:
            l = p + 1

def quickselect_hoare(a, k, l=0, r=None):
    if r is None: r = len(a) - 1
    while l < r:
        j = hoare_partition(a, l, r)
        if k <= j:
            r = j       # search left: [l..j]
        else:
            l = j + 1   # search right: [j+1..r]
    return a[l]


def kth_order_lomuto(arr, l, r, k_order):

    j = lomuto_partition(arr, l, r)
    if l >= r:
        return arr[j]

    if j == k_order:
        return arr[j]
    elif k_order < j:
        return kth_order_lomuto(arr, l, j - 1, k_order)
    elif k_order > j:
        return kth_order_lomuto(arr, j + 1, r, k_order)

arr = [6, 19, 4, 12, 14, 9, 15, 7, 8, 11, 3, 13, 2, 5, 10]
print(f'Sorted: {sorted(arr)}')

k_order_from_1 = 1
res = kth_order_lomuto(arr, 0, len(arr) - 1, k_order_from_1 - 1)
print(f'res: {res}')

for k_order_from_1 in range(1, len(arr) + 1):
    arr = [6, 19, 4, 12, 14, 9, 15, 7, 8, 11, 3, 13, 2, 5, 10]
    res = kth_order_lomuto(arr, 0, len(arr) - 1, k_order_from_1 - 1)
    print(f'k_order_from_1: {k_order_from_1} Res: {res}')


