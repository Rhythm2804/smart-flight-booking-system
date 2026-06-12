"""Common search algorithms."""

from __future__ import annotations

from typing import Sequence, Optional


def linear_search(values: Sequence[int], target: int) -> Optional[int]:
    """Return index of target using linear search, or None if not found."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return None


def binary_search(values: Sequence[int], target: int) -> Optional[int]:
    """Return index of target using binary search, or None if not found."""
    left = 0
    right = len(values) - 1
    while left <= right:
        mid = (left + right) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return None
