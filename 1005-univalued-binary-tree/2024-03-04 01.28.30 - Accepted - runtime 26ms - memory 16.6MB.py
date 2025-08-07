# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isUnivalTree(self, root: Optional[TreeNode]) -> bool:
      base = root.val
      ans = True
      def dfs(root):
        nonlocal ans
        if root is None:
          return 

        if root.val != base:
          ans = False
        dfs(root.left)
        dfs(root.right)

        return ans

      return dfs(root)   
        