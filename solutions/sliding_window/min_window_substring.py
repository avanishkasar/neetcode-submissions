from collections import Counter


def min_window(s: str, t: str) -> str:
    if not t or not s:
        return ""
    need = Counter(t)
    window: dict[str, int] = {}
    have, required = 0, len(need)
    best = (-1, -1)
    best_len = float("inf")
    left = 0
    for right, ch in enumerate(s):
        window[ch] = window.get(ch, 0) + 1
        if ch in need and window[ch] == need[ch]:
            have += 1
        while have == required:
            if (right - left + 1) < best_len:
                best = (left, right)
                best_len = right - left + 1
            l_ch = s[left]
            window[l_ch] -= 1
            if l_ch in need and window[l_ch] < need[l_ch]:
                have -= 1
            left += 1
    l, r = best
    return s[l : r + 1] if best_len != float("inf") else ""
