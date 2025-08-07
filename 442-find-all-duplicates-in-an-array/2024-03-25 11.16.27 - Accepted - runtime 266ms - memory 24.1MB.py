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

