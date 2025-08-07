class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
      maxPeri = 0
      nums.sort()
      
      for i in range(len(nums)-2):
        tri = nums[i:i+3]
        if sum(tri[:2]) > tri[-1]:
          maxPeri = max(maxPeri, sum(tri))
        
      return maxPeri