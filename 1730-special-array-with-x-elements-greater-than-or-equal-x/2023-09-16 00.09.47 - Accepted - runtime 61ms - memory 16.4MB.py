class Solution:
  def specialArray(self, nums: list[int]) -> int:
    c = 0
    maxi = max(nums)
    for i in range(1,maxi+1):
      for j in range(len(nums)):
        if nums[j] >= i: c += 1
      if i == c:
        return i
      else: c = 0
      
    return -1

s = Solution()
print(s.specialArray(nums = [3,5]))