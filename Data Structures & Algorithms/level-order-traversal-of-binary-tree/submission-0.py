from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        e = deque([root])
        ans = []
        while e:
            level = []
            for _ in range(len(e)):
                n = e.popleft()
                level.append(n.val)
                left = n.left
                right = n.right
                if n.left is not None:
                    e.append(n.left)
                if n.right is not None:
                    e.append(n.right)
            ans.append(level)
        return ans
