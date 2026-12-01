def permute(nums: list[int]) -> list[list[int]]:
    res: list[list[int]] = []

    def backtrack(idx: int) -> None:
        if idx == len(nums):
            res.append(nums[:])
            return
        for i in range(idx, len(nums)):
            nums[idx], nums[i] = nums[i], nums[idx]
            backtrack(idx + 1)
            nums[idx], nums[i] = nums[i], nums[idx]

    backtrack(0)
    return res


def permute_sorted(nums: list[int]) -> list[list[int]]:
    return sorted(permute(nums[:]))
