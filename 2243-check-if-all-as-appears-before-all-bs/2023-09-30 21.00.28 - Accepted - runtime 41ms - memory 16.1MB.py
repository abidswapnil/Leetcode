class Solution:
    def checkString(self, s: str) -> bool:
      stack = []
      for l in s:
        if stack and stack[-1]=='b'and l == 'a': return False
        stack.append(l)
      return True  