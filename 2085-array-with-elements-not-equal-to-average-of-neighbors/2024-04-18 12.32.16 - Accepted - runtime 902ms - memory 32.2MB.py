class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
      i, j, k = 0, 2, 1
      
      while k < len(nums) - 1:
        while (nums[i]+nums[j])//2 == nums[k]:
          nums[j], nums[k] = nums[k], nums[j]
          i -= 1
          j -= 1
          k -= 1
        i += 1
        j += 1
        k += 1
      
      return nums