class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
      m = {}
      
      for n in nums:
        m[n] = m.get(n, 0) + 1
      
      nums[:] = sorted(nums, key=lambda x:(m[x], -x))
      
      return nums