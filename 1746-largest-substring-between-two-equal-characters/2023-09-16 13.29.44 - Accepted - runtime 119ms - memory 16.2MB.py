class Solution:
  def maxLengthBetweenEqualCharacters(self, s: str) -> int:
    stack = []
    longest = -1
    
    i, j = 0, 0+1
    
    while i < len(s):
      while j < len(s):
        if s[j] == s[i]:
          if len(stack) > longest:
            longest = len(stack)
          stack.append(s[i])
        else:
          stack.append(s[j])
        j += 1
      i +=1; j = i + 1
      stack = []
      
    return longest
        

s = Solution()
print(s.maxLengthBetweenEqualCharacters(s = "mgntdygtxrvxjnwksqhxuxtrv"))