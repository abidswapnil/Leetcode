class Solution:
  def findDuplicates(self, nums: list[int]) -> list[int]:
    nums.sort()
    stack = []
    prev = None
    for n in nums:
      if prev and prev == n:
        stack.append(n)
      prev = n
    return stack

s = Solution()
print(s.findDuplicates(nums = [4,3,2,7,8,2,3,1]))

#[1, 2, 2, 3, 3, 4, 7, 8]
