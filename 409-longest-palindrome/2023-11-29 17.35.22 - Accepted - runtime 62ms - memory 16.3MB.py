class Solution:
    def longestPalindrome(self, s: str) -> int:
      dic = {l:s.count(l) for l in s}
      eve, odd = 0, []
      
      for i in dic:
        if not dic[i]%2:
          eve += dic[i]
        else:
          odd.append(dic[i])

      if odd:
        odd.sort()
        eve += odd[-1]
        odd.pop()
        for i in odd:
          eve += i-1
      
      return eve