class Solution:
    def minPartitions(self, n: str) -> int:
      return sorted(int(n) for n in list(n))[-1]