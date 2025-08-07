class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
      ans = 0
      for num in nums:
        div, mod = divmod(num, 3)
        if num % 3: ans += min(mod, abs(3 - mod))

      return ans
        