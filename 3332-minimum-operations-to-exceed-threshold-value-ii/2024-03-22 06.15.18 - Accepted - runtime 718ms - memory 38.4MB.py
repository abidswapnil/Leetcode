class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
      heapq.heapify(nums)
      ans = 0
      while nums[0] < k:
        a = heapq.heappop(nums)
        b= heapq.heappop(nums)
        temp = min(a, b)*2 + max(a,b)
        heapq.heappush(nums, temp)
        ans += 1
      
      return ans