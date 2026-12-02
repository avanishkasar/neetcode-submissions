def rotate_array(nums: list[int], k: int) -> list[int]:
    if not nums:
        return nums
    k %= len(nums)
    nums[:] = nums[-k:] + nums[:-k] if k else nums[:]
    return nums
