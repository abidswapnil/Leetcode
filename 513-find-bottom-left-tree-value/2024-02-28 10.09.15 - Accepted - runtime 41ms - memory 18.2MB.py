# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        stack = []
        level_nodes = [root]

        while level_nodes:
          next_level_nodes = []

          for node in level_nodes:
            if node.left: next_level_nodes += [node.left]
            if node.right: next_level_nodes += [node.right]

          stack += [level_nodes]
          level_nodes = next_level_nodes

        return stack[-1][0].val  
