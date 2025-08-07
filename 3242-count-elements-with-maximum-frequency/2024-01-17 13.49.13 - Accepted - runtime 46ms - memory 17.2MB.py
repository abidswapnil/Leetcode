class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
      ans = 0
      res = Counter(nums)
      mx_freq = max(res.values())
      for val in res.values():
        if val == mx_freq:
          ans += val
      return ans    
