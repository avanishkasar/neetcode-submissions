def contains_duplicate(nums: list[int]) -> bool:
    seen: set[int] = set()
    for val in nums:
        if val in seen:
            return True
        seen.add(val)
    return False
