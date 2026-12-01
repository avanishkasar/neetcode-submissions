def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    if not intervals:
        return 0
    ordered = sorted(intervals, key=lambda x: x[1])
    removed = 0
    prev_end = ordered[0][1]
    for s, e in ordered[1:]:
        if s < prev_end:
            removed += 1
        else:
            prev_end = e
    return removed
