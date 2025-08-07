class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
      res = Counter(nums)
      mx_freq = max(res.values())
      n = list(res.values()).count(mx_freq)
      
      return n*mx_freq  
