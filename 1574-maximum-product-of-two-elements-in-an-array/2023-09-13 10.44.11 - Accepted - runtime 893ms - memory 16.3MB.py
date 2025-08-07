class Solution:
  def maxProduct(self, nums: list[int]) -> int:
    i, j = 0, 0+1
    max_prod = 0
    
    while i < j < len(nums):
      max_prod = max(max_prod, (nums[i]-1)*(nums[j]-1))
      if j == len(nums)-1:
        i +=1; j = i+1
      else: j +=1
    return max_prod


s = Solution()
print(s.maxProduct(nums = [3,4,5,2]))