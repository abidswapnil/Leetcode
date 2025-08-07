class Solution:
    def maximumBags(self, capacity: List[int], rocks: List[int], additionalRocks: int) -> int:
      need = sorted(capacity[i]-rocks[i] for i in range(len(capacity)))
      ans = 0
      for n in need:
        if n <= additionalRocks:
          ans += 1
        additionalRocks -= n
      return ans 