class Solution:
    def removeOuterParentheses(self, s: str) -> str:
      m, tmp, res = 0, [], ''

      for i in range(len(s)):
        if s[i] == '(':
          m += 1
        else:
          m -= 1
        if tmp and not m:
          tmp.pop(0)
          res += ''.join(tmp)
          tmp = []
        else:
          tmp.append(s[i])

      return res   