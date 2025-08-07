class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
      stack, prev, res =[[s[0], 1]], s[0], ''
      
      for i in range(1, len(s)):
        if stack and s[i] == prev:
          stack[-1][1] += 1
        else:
          stack.append([s[i], 1])
        
        if not stack[-1][1] % k:
          stack.pop()
        
        prev = stack[-1][0] if stack else s[i]

          
      for a, b in stack:
        res += a*b

      return res