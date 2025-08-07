# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
      ans = []
      level = [root]

      while level:
        nLevel = []

        for node in level:
          if node.left: nLevel.append(node.left)
          if node.right: nLevel.append(node.right)
        
        ans += [sum(n.val for n in level)/len(level)]
        level = nLevel
        

      return ans  
      
