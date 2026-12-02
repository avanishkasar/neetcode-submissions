def is_happy(n: int) -> bool:
    def step(num: int) -> int:
        s = 0
        while num:
            num, d = divmod(num, 10)
            s += d * d
        return s

    slow = n
    fast = step(n)
    while fast != 1 and slow != fast:
        slow = step(slow)
        fast = step(step(fast))
    return fast == 1
