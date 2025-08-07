class Solution:
    def customSortString(self, order: str, s: str) -> str:
      map = {j: k for k, j in enumerate(order)}
      res = [x for x in s if x in order]
      ans = [x for x in s if x not in order]
      res = sorted(res, key=lambda x:map[x])
      return ''.join(res)+''.join(ans)