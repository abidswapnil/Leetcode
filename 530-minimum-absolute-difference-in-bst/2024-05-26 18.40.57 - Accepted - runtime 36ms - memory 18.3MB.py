# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
      mini = float('inf')
      q = deque()
      q.append(root)
      vals = []

      while q:
        curr = q.popleft()
        if curr.left: q.append(curr.left)
        if curr.right: q.append(curr.right)
        vals.append(curr.val)
      
      vals.sort()
      for i in range(1, len(vals)):
        mini = min(mini, abs(vals[i-1] - vals[i]))  

      return mini    



           
        