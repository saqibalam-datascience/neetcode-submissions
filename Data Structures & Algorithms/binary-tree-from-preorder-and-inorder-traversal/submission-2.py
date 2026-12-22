class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        self.preorder = preorder
        self.pre_idx = 0
        self.inorder_map = {val: idx for idx, val in enumerate(inorder)}

        return self.solve(0, len(inorder) - 1)

    def solve(self, left: int, right: int) -> Optional[TreeNode]:
        if left > right:
            return None

        root_val = self.preorder[self.pre_idx]
        self.pre_idx += 1
        root = TreeNode(root_val)

        mid = self.inorder_map[root_val]

        root.left = self.solve(left, mid - 1)
        root.right = self.solve(mid + 1, right)

        return root
