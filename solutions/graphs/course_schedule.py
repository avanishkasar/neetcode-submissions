from collections import deque


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    indegree = [0] * num_courses
    adj: list[list[int]] = [[] for _ in range(num_courses)]
    for dest, src in prerequisites:
        adj[src].append(dest)
        indegree[dest] += 1
    q = deque(i for i in range(num_courses) if indegree[i] == 0)
    visited = 0
    while q:
        cur = q.popleft()
        visited += 1
        for nxt in adj[cur]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return visited == num_courses
