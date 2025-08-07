class Solution:
    def lastNonEmptyString(self, s: str) -> str:
      c = Counter(s)
      mx = max(c.values())
      res = []

      for l in s[::-1]:
        if c[l] == mx and l not in res: res += [l]

      return ''.join(res[::-1])