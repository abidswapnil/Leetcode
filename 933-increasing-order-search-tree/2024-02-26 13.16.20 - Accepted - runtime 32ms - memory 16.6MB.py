# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def increasingBST(self, root: TreeNode) -> TreeNode:
      stack = []
      curr = temp = None
      def inOrder(root, stack):
        if root is None:
          return 

        inOrder(root.left, stack)
        stack += [root.val]
        inOrder(root.right, stack)
        
        return stack

      inOrder(root, stack)  

      while stack:
        node = TreeNode(stack.pop(0), left=None, right=None)
        if not curr: curr = node
        else: temp.right = node

        temp = node

      return curr   


        