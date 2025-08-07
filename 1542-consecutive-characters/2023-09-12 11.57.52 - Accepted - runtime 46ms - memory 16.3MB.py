class Solution:
  def maxPower(self, s: str) -> int:
    c = 1
    max_c = c
    prev = None
    for i in range(len(s)):
      if prev and prev == s[i]:
        c +=1
        if c > max_c:
          max_c = c
      else: c = 1
      prev = s[i]
    return max_c


s = Solution()
print(s.maxPower(s = "tourist"))