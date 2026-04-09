from random import randint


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


def quick_sort_lomuto(arr, l, r):
    if not arr:
        return []

    if l >= r:
        return

    j = lomuto_partition(arr, l, r)
    # print(arr)
    quick_sort_lomuto(arr, l, j - 1)
    quick_sort_lomuto(arr, j + 1, r)


arr = [1, 2, 5, 5, 4, 5]
print(f'Expected pivot value: {arr[(len(arr) - 1)//2]}')
j = lomuto_partition(arr, 0, len(arr) - 1)

print(f'j: {j}')
print(arr)

arr = [1, 2, 3, 5, 4, 5, 5]
quick_sort_lomuto(arr, 0, len(arr) - 1)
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
    quick_sort_lomuto(arr_sorted, 0, len(arr_sorted) - 1)
    if arr_sorted == expected_sorted[name]:
        print('PASSED')
    else:
        print('NOT PASSED')
        print(f'sort result: {arr_sorted}')
