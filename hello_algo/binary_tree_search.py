from collections import deque
from binary_tree import TreeNode


def traverse_by_breadth(root: TreeNode | None) -> list:
    if not root:
        return []
    res = []
    queue = deque()
    queue.append(root)

    while queue:
        curr = queue.popleft()
        res.append(curr.val)
        if curr.left:
            queue.append(curr.left)
        if curr.right:
            queue.append(curr.right)
    return res


def preod_traverse_by_depth(root: TreeNode):
    res = []
    def recur(node: TreeNode | None):
        if node is None:
            return None
        res.append(node)
        recur(node = node.left)
        recur(node = node.right)
    recur(root)
    return res


def gen_3l_bt() -> TreeNode:
    root = TreeNode(0)
    node1, node2 = TreeNode(1), TreeNode(2)
    node3, node4 = TreeNode(3), TreeNode(4)
    node5, node6 = TreeNode(5), TreeNode(6)
    root.left, root.right = node1, node2
    node1.left, node1.right = node3, node4
    node2.left, node2.right = node5, node6
    return root


def print_node(res: list[TreeNode]) -> None:
    temp_res = []
    for node in res:
        temp_res.append(node.val)
    print(temp_res)


if __name__ == "__main__":
    # Initialize
    test_bt = gen_3l_bt()
    print_node(preod_traverse_by_depth(test_bt))
