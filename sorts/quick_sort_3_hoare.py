from random import randint

def hoare_partition(arr, l, r, pivot_value_given = None):
    """
    Hoare partition scheme.

    pivot_value_given is added for test only. It must be an element of the array!
    Otherwise, the loops will be broken
    """

    i = l
    j = r
    if pivot_value_given is None:
        pivot_indx = l + (r - l) // 2
        pivot_value = arr[pivot_indx]
    else:
        pivot_value = pivot_value_given

    # print(f'Pivot value: {pivot_value}')

    while True:
        while arr[i] < pivot_value:
            i += 1
        while arr[j] > pivot_value:
            j -= 1

        if i >= j:
            break

        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1

    return j

def quick_sort_hoare(arr, l, r):

    if not arr:
        return []

    if l == r:
        return

    j = hoare_partition(arr, l, r)
    # print(arr)
    quick_sort_hoare(arr, l, j)
    quick_sort_hoare(arr, j + 1, r)

# arr = [1, 2, 3, 5, 4, 5, 5]
# arr = [4, 5]
# quick_sort_hoare(arr, 0, len(arr) - 1)
# print(arr)

# arr = [1, 2, 3, 5, 4, 5]
arr = [4, 5]
j = hoare_partition(arr, 0, len(arr) - 1, pivot_value_given = None)
print(f'j: {j}')
print(arr)


test_cases = {
    "empty_list": [],
    "single_element": [42],
    "already_sorted": [1, 2, 3, 4, 5],
    "reverse_sorted": [9, 7, 5, 3, 1],
    "all_equal": [7, 7, 7, 7, 7],
    "with_duplicates": [4, 2, 4, 3, 2, 1],
    "with_negatives": [-5, -1, -3, 2, 0, -2],
    "mixed_values": [10, -3, 5, 0, 7, -8, 2],
    "small_random": [8, 1, 6, 3, 9],
    "large_random": [5, 3, 8, 6, 2, 7, 4, 1, 9, 0]
}

expected_sorted = {
    "empty_list": [],
    "single_element": [42],
    "already_sorted": [1, 2, 3, 4, 5],
    "reverse_sorted": [1, 3, 5, 7, 9],
    "all_equal": [7, 7, 7, 7, 7],
    "with_duplicates": [1, 2, 2, 3, 4, 4],
    "with_negatives": [-5, -3, -2, -1, 0, 2],
    "mixed_values": [-8, -3, 0, 2, 5, 7, 10],
    "small_random": [1, 3, 6, 8, 9],
    "large_random": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
}

for name, arr in test_cases.items():
    print(f'TEST CASE: {arr}')
    arr_sorted = arr.copy()
    quick_sort_hoare(arr_sorted, 0, len(arr_sorted) - 1)
    if arr_sorted == expected_sorted[name]:
        print('PASSED')
    else:
        print('NOT PASSED')
        print(f'sort result: {arr_sorted}')

