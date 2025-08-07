class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
      c = Counter(nums)
      ans = 0
      for k, v in c.items():
        if v == 2:
          if not ans: ans = k
          else: ans ^= k
      return ans    
