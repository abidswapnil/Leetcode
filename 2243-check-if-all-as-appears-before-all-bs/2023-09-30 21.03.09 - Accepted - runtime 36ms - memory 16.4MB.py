class Solution:
    def checkString(self, s: str) -> bool:
      prev = None
      for l in s:
        if prev =='b'and l == 'a': return False
        prev = l
      return True