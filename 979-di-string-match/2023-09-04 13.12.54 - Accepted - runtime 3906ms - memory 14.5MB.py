class Solution(object):
  def diStringMatch(self, s):
    stack = [p for p in range(len(s)+1)]
    output = []
    
    for char in s:
      if char == "I":
        output.append(min(stack))
        stack.remove(min(stack))
      else:
        output.append(max(stack))
        stack.remove(max(stack))
        
    output.append(stack.pop())
    return output
  
s = Solution()
print(s.diStringMatch(s = "DDI"))