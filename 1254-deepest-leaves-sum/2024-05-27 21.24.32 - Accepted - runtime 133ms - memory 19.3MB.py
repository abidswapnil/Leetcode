# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deepestLeavesSum(self, root: Optional[TreeNode]) -> int:
      
      curr_level = []
      next_level = []
      ans = []

      if not root.left and not root.right: return root.val 
      curr_level.append(root)

      while curr_level:
        while curr_level:
          curr = curr_level.pop(0)
          if curr.left: next_level.append(curr.left)
          if curr.right: next_level.append(curr.right)
        ans.append(sum([node.val for node in next_level]))  
        curr_level = next_level
        next_level = []
      
      return ans[-2]


        

        