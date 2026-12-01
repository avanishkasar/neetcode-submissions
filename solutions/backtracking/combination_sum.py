def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    candidates.sort()
    res: list[list[int]] = []

    def dfs(start: int, cur: list[int], rem: int) -> None:
        if rem == 0:
            res.append(cur[:])
            return
        for i in range(start, len(candidates)):
            val = candidates[i]
            if val > rem:
                break
            cur.append(val)
            dfs(i, cur, rem - val)
            cur.pop()

    dfs(0, [], target)
    return res
