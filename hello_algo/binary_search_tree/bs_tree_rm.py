from binary_tree import TreeNode
from binary_tree_search import print_node, traverse_by_breadth


def sorted_array_to_bst(nums: list) -> TreeNode | None:
    if not nums:
        return None
    
    mid = len(nums) // 2
    root = TreeNode(nums[mid])
    
    root.left = sorted_array_to_bst(nums[:mid])
    root.right = sorted_array_to_bst(nums[mid + 1:])
    
    return root


def get_and_rm_min(root: TreeNode) -> int:
    """ BAD FUNCTION """
    prev, curr = None, root
    while curr.left:
        prev, curr = curr, curr.left
    #prev.left = None
    return curr.val


def remove_bst_node(root: TreeNode | None, num: int) -> TreeNode | None:
    """ BAD FUNCTION """
    if root is None:
        return

    prev = None
    tgt = root
    while tgt:
        if num == tgt.val:
            assert prev is not None 
            # When target degree is 0
            if tgt.left is None and tgt.right is None:
                if prev.left == tgt:
                    prev.left = None
                else:
                    prev.right = None

            # When degree is 1
            elif tgt.left is None or tgt.right is None:
                if tgt.left is None:
                    if prev.left == tgt:
                        prev.left = tgt.right
                    else:
                        prev.right = tgt.right
                else:
                    if prev.left == tgt:
                        prev.left = tgt.left
                    else:
                        prev.right = tgt.left

            # When degree is 2
            else:
                tgt.val = get_and_rm_min(tgt.right)

        prev = tgt
        if num < tgt.val:
            tgt = tgt.left
        else:
            tgt = tgt.right
    return root


def remove(root: TreeNode | None, val: int) -> TreeNode | None:
    if root is None:
        return None

    prev, tgt = None, root
    while tgt:
        if val == tgt.val:
            break
        prev = tgt
        if val < tgt.val:
            tgt = tgt.left
        else:
            tgt = tgt.right
    if tgt is None:
        return root

    # When target node degree is 0 or 1
    if tgt.left is None or tgt.right is None:
        nxt = tgt.left or tgt.right  # tgt.left | tgt.right | None
        if tgt is not root:
            assert prev is not None
            if prev.left is tgt:
                prev.left = nxt
            else:
                prev.right = nxt
            return root
        else:
            return nxt

 
    # When degree is 2
    else:
        #print("degree=2")
        sub_tgt = tgt.right
        while sub_tgt.left:
            sub_tgt = sub_tgt.left
        root = remove(root, sub_tgt.val)
        tgt.val = sub_tgt.val
        return root


if __name__ == "__main__":
    test_array = [i for i in range(1, 16)]
    test_root = sorted_array_to_bst(test_array)

    assert test_root is not None
    sneak = traverse_by_breadth(test_root) 
    print(sneak)
    remove(test_root, 1)
    sneak = traverse_by_breadth(test_root) 
    print(sneak)
    remove(test_root, 2)
    sneak = traverse_by_breadth(test_root)
    print(sneak)
    remove(test_root, 4)
    sneak = traverse_by_breadth(test_root)
    print(sneak)

    #test_root_ii = TreeNode(5)
    #test_root_ii = remove(test_root_ii, 5)
    #print(traverse_by_breadth(test_root_ii))


    #test_array_ii = [1, 5]
    #test_root_iii = sorted_array_to_bst(test_array_ii)
    #test_root_iii = remove(test_root_iii, 5)
    #print(traverse_by_breadth(test_root_iii))
