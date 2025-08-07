class Solution:
  def minSubsequence(self, nums: list[int]) -> list[int]:
    out = []
    nums.sort()
    for i in range(len(nums)-1, -1, -1):
      out.append(nums[i])
      if sum(out) > sum(nums[:i]):
        break
    return out
    
s = Solution()
print(s.minSubsequence([4,4,7,6,7]))