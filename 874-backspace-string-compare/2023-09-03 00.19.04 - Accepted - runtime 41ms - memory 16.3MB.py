class Solution:
  def backspaceCompare(self, s: str, t: str) -> bool:
    stack = []
    for char in s:
      if char != '#':
        stack.append(char)
      elif bool(stack):
        stack.pop()
        
    s1 = ''.join(stack)
    stack.clear()
    
    for char in t:
      if char != '#':
        stack.append(char)
      elif bool(stack):
        stack.pop()
        
    t1 = ''.join(stack)
    
    return s1==t1


s = Solution()
print(s.backspaceCompare(s = "ab#cc#", t = "ad#c"))
