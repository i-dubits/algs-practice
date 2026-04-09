
# Lomuto variation. IT does NOT work with quicksort!!

def lomuto_itmo_partition(arr, l, r, pivot_value_given = None):

    if pivot_value_given is None:
        pivot_indx = l + (r - l) // 2
        pivot_value = arr[pivot_indx]
    else:
        pivot_value = pivot_value_given

    indx_boundary = l
    for i in range(l, r + 1):
        if arr[i] < pivot_value:
            arr[indx_boundary], arr[i] = arr[i], arr[indx_boundary]
            indx_boundary += 1

    return indx_boundary

def quick_sort_lomuto_itmo(arr, l, r):

    if l >= r or r <= 0 or l < 0:
        return

    j = lomuto_itmo_partition(arr, l, r)
    quick_sort_lomuto_itmo(arr, l, j - 1)
    quick_sort_lomuto_itmo(arr, j + 1, r)


arr = [1, 2, 5, 5, 4, 5]
print(f'Expected pivot value: {arr[(len(arr) - 1)//2]}')
j = lomuto_itmo_partition(arr, 0, len(arr) - 1)

print(f'j: {j}')
print(arr)

arr = [1, 2, 3, 5, 4, 5, 5]
quick_sort_lomuto_itmo(arr, 0, len(arr) - 1)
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
    quick_sort_lomuto_itmo(arr_sorted, 0, len(arr_sorted) - 1)
    if arr_sorted == expected_sorted[name]:
        print('PASSED')
    else:
        print('NOT PASSED')
        print(f'sort result: {arr_sorted}')