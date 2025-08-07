class Solution:
    def minOperationsToMakeMedianK(self, nums: List[int], k: int) -> int:
      nums.sort()
      mid, ans = len(nums)//2, 0
      
      if k < nums[mid]:
        i = 0
        while i < mid + 1:
          if nums[i] > k: ans += abs(nums[i] - k)
          i += 1
      
      else:
        j = mid
        while j < len(nums):
          if nums[j] < k: ans += abs(nums[j] - k)
          j += 1
        
      return ans