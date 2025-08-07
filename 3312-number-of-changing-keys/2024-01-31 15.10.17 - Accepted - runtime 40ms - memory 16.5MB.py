class Solution:
    def countKeyChanges(self, s: str) -> int:
        stack, change = [], 0
        for i in range(len(s)):
          if stack and stack[-1] != s[i].lower() and stack[-1] != s[i].upper():
            change += 1
          stack.append(s[i])

        return change