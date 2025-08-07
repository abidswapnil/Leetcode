class Solution:
  def maxProduct(self, nums: list[int]) -> int:
    i, j = 0, 0+1
    max_prod = 0
    
    while i < len(nums):
      while j < len(nums):
        max_prod = max(max_prod, (nums[i]-1)*(nums[j]-1))
        j += 1
      i += 1; j = i +1
    return max_prod


s = Solution()
print(s.maxProduct(nums = [3,7]))