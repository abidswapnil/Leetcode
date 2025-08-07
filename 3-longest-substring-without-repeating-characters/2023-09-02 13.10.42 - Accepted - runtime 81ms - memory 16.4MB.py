class Solution(object):
  def lengthOfLongestSubstring(self, s):
    temp = 0
    i = 0
    
    stack = []
    max = 0
    
    if len(s) == 1:
      return 1
    
    while i < len(s):
      if s[i] not in stack:
        if not stack:
          temp = i
        stack.append(s[i])
        i+=1
      else:
        if s[i] != s[i-1]:
          stack.remove(stack[0])
          temp +=1
        else:
         stack.clear()
        
      local_max = i-temp
      if local_max > max:
        max = local_max
        
    return max


s = Solution()
print(s.lengthOfLongestSubstring(s = "bbbbb"))