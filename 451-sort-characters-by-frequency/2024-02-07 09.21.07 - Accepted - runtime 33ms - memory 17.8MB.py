class Solution:
    def frequencySort(self, s: str) -> str:
      c, res = Counter(s), ''
      C = sorted(c.keys(), key=lambda x:-c[x])
      for l in C: res += l*c[l]
      return res