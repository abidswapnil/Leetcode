class Solution:
  def maxDepth(self, s: str) -> int:
    stack = []
    map = {"(": ")"}
    
    nesting_depth = 0
    max_depth = float('-inf')
    
    for c in s:
      flag = 1 if c == "(" else 0
      if c == "(" or c == ")":
        if stack and c == map[stack[-1]]:
          stack.pop()
        elif flag:
          stack.append(c)
        nesting_depth = len(stack)
        
      if nesting_depth > max_depth:
        max_depth = nesting_depth

    return max_depth


s = Solution()
print(s.maxDepth(s = "(1+(2*3)+((8)/4))+1"))

# ['(', '(', ')', '(', '(', ')', ')', ')']