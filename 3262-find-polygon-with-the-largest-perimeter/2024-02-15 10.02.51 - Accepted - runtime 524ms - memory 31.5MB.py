class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
      nums.sort()
      sum_val = sum(nums)
      ans = -1
      
      for i in range(len(nums)-1, -1, -1):
        prev = sum_val - nums[i]
        if nums[i] < prev:ans = sum_val
        else:sum_val -= nums[i]
      
      return ans