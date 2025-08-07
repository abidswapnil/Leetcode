class Solution:
  def arraySign(self, nums: list[int]) -> int:
    prod = 1
    for n in nums:
      prod *=n
    if prod > 0: return 1
    elif prod < 0: return -1
    else: return 0

s = Solution()
print(s.arraySign(nums = [1,5,0,2,-3]))