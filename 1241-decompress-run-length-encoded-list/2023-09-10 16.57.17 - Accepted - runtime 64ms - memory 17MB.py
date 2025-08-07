class Solution:
  def decompressRLElist(self, nums: list[int]) -> list[int]:
    pairs = [[nums[i], nums[i+1]] for i in range(0, len(nums), 2)]
    
    res = []
    
    for pair in pairs:
      freq, val = pair
      res += [val]*freq
  
    return res

s = Solution()
print(s.decompressRLElist(nums = [1,1,2,3]))