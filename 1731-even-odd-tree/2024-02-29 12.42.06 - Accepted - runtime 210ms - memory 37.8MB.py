# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isEvenOddTree(self, root: Optional[TreeNode]) -> bool:
      level, l = [root], 0

      while level:
        next_level, prev = [], None

        for node in level:
          if ((l%2 and (node.val%2 or prev and prev <= node.val)) 
          or (not l%2 and (not node.val%2 or prev and prev >= node.val))):
            return False 

          if node.left: next_level += [node.left]
          if node.right: next_level += [node.right]
          prev = node.val

        level = next_level
        l += 1

      return True  

      
      


        