class Solution:
    def kthFactor(self, n: int, k: int) -> int:
      ans = set()
      for i in range(1, int(n ** 0.5) + 1):
        if not n % i:
          ans.add(i)
          ans.add(n//i)
      
      ans = sorted(list(ans))
      if len(ans) < k: return -1
      return ans[k-1]