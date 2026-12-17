from binary_tree import TreeNode
from bs_tree_rm import sorted_array_to_bst
from collections import deque


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        """ DFS essentially. """
        s = Solution()
        def recurse(root: TreeNode | None) -> int:
            if root is None:
                return 0
            left_max = s.maxDepth(root.left)
            right_max = s.maxDepth(root.right)
            return max(left_max, right_max) + 1
        return recurse(root)

    def maxDepthII(self, root: TreeNode | None) -> int:
        """ BFS """
        if root is None:
            return 0
        temp, queue, res = deque(), deque(), 0
        queue.append(root)

        while queue:
            # Clear the queue
            for _ in range(len(queue)):
                curr = queue.popleft()
                if curr.left:
                    temp.append(curr.left)
                if curr.right:
                    temp.append(curr.right)
            res += 1
            # Switch the tag to clear temp
            queue, temp = temp, queue
        return res


    def traverse_by_layer(self, root: TreeNode | None) -> list:
        if root is None:
            return []

        res, queue = [], deque([root])
        while queue:
            layer_len = len(queue)
            temp = []
            for _ in range(layer_len):
                curr = queue.popleft()
                temp.append(curr.val) 
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            res.append(temp)
        return res


    def kthSmallest(self, root: TreeNode | None, k: int) -> int | None:
        res = None
        def in_order_recur(node: TreeNode | None):
            nonlocal k, res
            if res is not None:
                return
            if node is None:
                return
            in_order_recur(node.left)
            #print(node.val)
            k -= 1 
            if k == 0:
                res = node.val
            in_order_recur(node.right)

        in_order_recur(root)
        return res


if __name__ == "__main__":
    tests = [
        [3, 9, 20, None, None, 15, 7],
        [1, None, 2],
    ]

    s = Solution()
    test_roots = [sorted_array_to_bst(t) for t in tests]
    for root in test_roots:
        #print(s.maxDepth(root))
        #print(s.maxDepthII(root))
        pass

    tests_ii = [
        [i for i in range(1, 16)],
        #[1, 2, 3],
    ]
    test_roots_ii = [sorted_array_to_bst(t) for t in tests_ii]
    for root in test_roots_ii:
        #print(s.traverse_by_layer(root))
        print(s.kthSmallest(root, 1))
