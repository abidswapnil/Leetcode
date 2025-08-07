class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
      max_per = 0
      nums.sort()
      
      for i in range(0, len(nums)-2):
        tri = sorted(nums[i:i+3])
        if sum(tri[:2]) > tri[-1]:
          max_per = max(max_per, sum(tri))
        
      return max_per