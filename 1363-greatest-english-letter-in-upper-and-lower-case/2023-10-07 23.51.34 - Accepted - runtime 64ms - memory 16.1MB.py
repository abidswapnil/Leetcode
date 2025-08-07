class Solution:
    def greatestLetter(self, s: str) -> str:
      _s = sorted(s)[::-1]
      stack = []
      for l in _s:
        if stack and (l.isupper() and l.lower() in stack):
          return l.upper()
        else: stack.append(l)
      return ''