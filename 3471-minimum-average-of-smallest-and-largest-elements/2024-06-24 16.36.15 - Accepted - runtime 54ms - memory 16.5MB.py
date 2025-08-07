class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
      res = []
      nums.sort()
      while nums:
        heapq.heappush(res, (nums.pop(0)+nums.pop())/ 2)

      return heapq.heappop(res)