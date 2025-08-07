# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def mergeTrees(self, t1: TreeNode, t2: TreeNode) -> TreeNode:
      def dfs(t1, t2):
        if t1 is None and t2 is None:
          return t1
        if t2 is None:
          return t1
        if t1 is None:
          return t2  
        
        t1.val += t2.val

        t1.left = dfs(t1.left, t2.left)
        t1.right = dfs(t1.right, t2.right)
        return t1

      return dfs(t1=t1, t2=t2)
          



