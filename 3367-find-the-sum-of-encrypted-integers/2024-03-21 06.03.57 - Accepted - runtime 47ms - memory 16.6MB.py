class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
      ans = 0
      for n in nums:
        div, rem = divmod(n, 10)
        mx, l = 0, 0

        while div or rem:
          mx = max(mx, rem)
          l += 1
          div, rem = divmod(div, 10)
        ans += int(str(mx)*l)

      return ans 