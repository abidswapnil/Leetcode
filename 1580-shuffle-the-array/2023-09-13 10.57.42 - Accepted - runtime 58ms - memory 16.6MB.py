class Solution:
  def shuffle(self, nums: list[int], n: int) -> list[int]:
    output = []
    nums[:] = [(i, j) for i, j in zip(nums[:n], nums[n:])]
    for l in nums:
      output.extend(l)
    
    return output


s = Solution()
print(s.shuffle(nums = [1,1,2,2], n = 2))
