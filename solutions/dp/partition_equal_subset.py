def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = {0}
    for num in nums:
        next_dp = set(dp)
        for s in dp:
            if s + num == target:
                return True
            if s + num < target:
                next_dp.add(s + num)
        dp = next_dp
    return target in dp
