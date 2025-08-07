class Solution:
    def canSortArray(self, nums: List[int]) -> bool:
      if sorted(nums) == nums: return True
      bits = [bin(x).count('1') for x in nums]
      prev, res, i, ind = None, [], 0, None
      
      while i < len(nums):
        if prev and prev != bits[i]:
          if ind: res += sorted(nums[ind:i])
          else: res += sorted(nums[:i])
          ind = i
        prev = bits[i]
        i += 1

      res += sorted(nums[ind:])
      
      return res == sorted(nums)
