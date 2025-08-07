class Solution:
    def minimumSum(self, n: int, k: int) -> int:
      temp = {k-1}
      j, ans = 2, 1
      
      while n > 1:
        if j in temp: j += 1
        else: 
          n -= 1
          temp.add(k-j)
          ans += j
          j += 1
      return ans