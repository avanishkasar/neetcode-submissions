from collections import deque


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right


def invert_tree(root: TreeNode | None) -> TreeNode | None:
    if not root:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


def invert_from_list(vals: list[int | None]) -> list[int | None]:
    if not vals:
        return []
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    for i, node in enumerate(nodes):
        if node:
            li, ri = 2 * i + 1, 2 * i + 2
            if li < len(nodes):
                node.left = nodes[li]
            if ri < len(nodes):
                node.right = nodes[ri]
    inv = invert_tree(nodes[0])
    out: list[int | None] = []
    q = deque([inv])
    while q:
        cur = q.popleft()
        if cur:
            out.append(cur.val)
            q.append(cur.left)
            q.append(cur.right)
        else:
            out.append(None)
    while out and out[-1] is None:
        out.pop()
    return out
