def count_substrings(s: str) -> int:
    total = 0
    n = len(s)

    def expand(l: int, r: int) -> int:
        cnt = 0
        while l >= 0 and r < n and s[l] == s[r]:
            cnt += 1
            l -= 1
            r += 1
        return cnt

    for i in range(n):
        total += expand(i, i) + expand(i, i + 1)
    return total
