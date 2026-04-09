#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from IPython.core.debugger import set_trace
from random import randint

def partition(arr, l, r, pivot_value_for_tests = None):
    mid = l + (r - l) // 2
    if pivot_value_for_tests is not None:
        value = pivot_value_for_tests
    else:
        value = arr[mid]
    i = l
    j = r

    while i <= j:
        while arr[i] < value:
            i += 1

        while arr[j] > value:
            j -= 1

        if i >= j:
            break

        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1

    return j, i

arr = [1, 2, 3, 5, 4, 5, 7]
indx_j, indx_i = partition(arr, 0, len(arr) - 1, 5)
print(f'j: {indx_j}; i: {indx_i}')



