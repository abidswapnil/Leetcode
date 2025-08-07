class Solution:
    def countKeyChanges(self, s: str) -> int:
        prev, change = None, 0
        for i in range(len(s)):
          if prev and prev != s[i].lower() and prev != s[i].upper():
            change += 1
          prev = s[i]

        return change