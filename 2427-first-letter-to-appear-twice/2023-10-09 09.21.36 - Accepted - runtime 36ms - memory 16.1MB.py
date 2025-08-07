class Solution:
    def repeatedCharacter(self, s: str) -> str:
      stack = []
      
      for a in s:
        if stack and a in stack:
          return a
        stack.append(a)