class Solution:
  def kLengthApart(self, nums: list[int], k: int) -> bool:
    temp = 0
    prev = None
    for i in range(len(nums)):
      if nums[i]:
        temp = i
        if prev is not None and temp-prev <= k:
          return False
        prev = temp
    return True

s = Solution()
print(s.kLengthApart(nums = [1,0,0,0,1,0,0,1], k = 2))