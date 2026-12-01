def two_sum_sorted(numbers: list[int], target: int) -> list[int]:
    lo, hi = 0, len(numbers) - 1
    while lo < hi:
        cur = numbers[lo] + numbers[hi]
        if cur == target:
            return [lo + 1, hi + 1]
        if cur < target:
            lo += 1
        else:
            hi -= 1
    return []
