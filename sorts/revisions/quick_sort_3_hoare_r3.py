

def quicksort_hoare(arr: list[int], l: int, r: int) -> list[int]:
    if len(arr) <= 1:
        return arr

    if l < r:
        piv_ind = piv_arrange(arr, l, r)
        quicksort_hoare(arr, l, piv_ind)
        quicksort_hoare(arr, piv_ind + 1, r)

    return arr


def piv_arrange(arr: list[int], l: int, r: int):
    piv_ind = l + (r - l) // 2
    piv_val = arr[piv_ind]

    while True:
        while arr[l] < piv_val:
            l += 1
        while arr[r] > piv_val:
            r -= 1

        if l >= r:
            break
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
    got = quicksort_hoare(arr[:], 0, len(arr) - 1)   # arr[:] so original test case is not modified
    if got != exp:
        err_count += 1
    assert got == exp, f"failed on {arr}: got {got}, expected {exp}"
print(f'Number of errors: {err_count}')
