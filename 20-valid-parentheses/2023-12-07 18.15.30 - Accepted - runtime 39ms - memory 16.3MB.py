class Solution:
    def isValid(self, s: str) -> bool:
      m = {'(': ')', '{': '}', '[': ']'}
      stack = []
      
      for p in s:
        if stack:
          if p == m[stack[-1]]:
            stack.pop()
          elif p in m:
            stack.append(p)
          else:
            return False
        elif p not in m:
          return False
        else:
          stack.append(p)
      return not stack 