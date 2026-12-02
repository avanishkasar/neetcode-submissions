def insert_interval(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    res: list[list[int]] = []
    ns, ne = new_interval
    for i, (s, e) in enumerate(intervals):
        if ne < s:
            res.append([ns, ne])
            return res + intervals[i:]
        elif ns > e:
            res.append([s, e])
        else:
            ns = min(ns, s)
            ne = max(ne, e)
    res.append([ns, ne])
    return res
