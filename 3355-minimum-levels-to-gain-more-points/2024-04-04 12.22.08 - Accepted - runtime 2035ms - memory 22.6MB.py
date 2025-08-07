class Solution:
    def minimumLevels(self, possible: List[int]) -> int:
      prefixSum = 0
      for i in range(len(possible)):
        if not possible[i]: prefixSum -=1
        else: prefixSum += 1
        possible[i] = prefixSum

      for j in range(len(possible)-1):
        if possible[-1] - possible[j] < possible[j]: return j + 1

      return -1