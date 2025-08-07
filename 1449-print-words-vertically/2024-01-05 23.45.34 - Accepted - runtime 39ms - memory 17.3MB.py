class Solution:
    def printVertically(self, s: str) -> List[str]:
      l = max(len(x) for x in s.split())
      s = [x+' '*abs(l- len(x)) for x in s.split()]
      return [''.join(list(y)).rstrip(' ') for y in zip(*s)]
