# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
      def dfs(root, h):
        if root is None:
          return h

        h += 1

        ans = max(dfs(root.left, h), dfs(root.right, h))
        return ans

      return dfs(root=root, h=0)    