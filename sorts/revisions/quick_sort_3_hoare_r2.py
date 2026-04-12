


def quicksort_hoare(arr: list[int], start: int|None = None, end: int|None = None) -> list[int]:

    if len(arr) == 0:
        return []

    if start is None and end is None:
        start = 0
        end = len(arr) - 1

    if start >= end:
        return arr

    ind_res = pivot_arrange(arr, start, end)
    quicksort_hoare(arr, start, ind_res)
    quicksort_hoare(arr, ind_res + 1, end)

    return arr


def pivot_arrange(arr: list[int], start: int, end: int) -> int:
    """Pivot must be an element of the array"""
    l = start
    r = end

    piv_ind = start + (end - start) // 2
    piv_val = arr[piv_ind]

    if l == r:
        return r

    while l<=r:
        while arr[l] < piv_val:
            l += 1
        while arr[r] > piv_val:
            r -= 1

        if l >= r:
            return r

        arr[l], arr[r] = arr[r], arr[l]
        l += 1
        r -= 1

    return r


inp_list = [
    [],                  # empty
    [1],                 # single element
    [2, 1],              # two elements unsorted
    [1, 2],              # two elements sorted
    [1, 1],              # two equal elements
    [1, 2, 3],           # already sorted
    [3, 2, 1],           # reverse sorted
    [2, 1, 3],           # pivot-in-middle type case
    [2, 3, 1],           # another small permutation
    [1, 3, 2],           # another small permutation
    [5, 5, 5],           # all equal
    [2, 2, 1],           # duplicates
    [2, 1, 2],           # duplicates around pivot
    [1, 2, 2],           # duplicates sorted-ish
    [3, 1, 2, 1],        # duplicates mixed
    [4, 3, 2, 1],        # reverse sorted 4 elems
    [1, 2, 3, 4],        # sorted 4 elems
    [2, 4, 1, 3],        # random small
    [0, -1, 1],          # includes negative
    [-3, -1, -2],        # all negative
    [0, 0, -1, 1],       # zero + duplicates
    [10, -10, 0, 5, -5]  # mixed signs
]

expected = [
    [],
    [1],
    [1, 2],
    [1, 2],
    [1, 1],
    [1, 2, 3],
    [1, 2, 3],
    [1, 2, 3],
    [1, 2, 3],
    [1, 2, 3],
    [5, 5, 5],
    [1, 2, 2],
    [1, 2, 2],
    [1, 2, 2],
    [1, 1, 2, 3],
    [1, 2, 3, 4],
    [1, 2, 3, 4],
    [1, 2, 3, 4],
    [-1, 0, 1],
    [-3, -2, -1],
    [-1, 0, 0, 1],
    [-10, -5, 0, 5, 10]
]

err_count = 0
for arr, exp in zip(inp_list, expected):
    got = quicksort_hoare(arr[:])   # arr[:] so original test case is not modified
    if got != exp:
        err_count += 1
    assert got == exp, f"failed on {arr}: got {got}, expected {exp}"
print(f'Number of errors: {err_count}')
