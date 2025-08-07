# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def evaluateTree(self, root: Optional[TreeNode]) -> bool:
      def dfs(root, ans):
        if root.val == 1:
          return True
        if root.val == 0:
          return False  

        if root.val == 2:
          ans = dfs(root.left, ans) or dfs(root.right, ans)
        if root.val == 3:
          ans = dfs(root.left, ans) and dfs(root.right, ans)
        return ans

      return dfs(root=root, ans=None)      

        