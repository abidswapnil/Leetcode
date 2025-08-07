class Solution:
    def isHappy(self, n: int) -> bool:
      temp, sqSum = [], 0

      while sqSum != 1:
        div = n // 10
        sqSum = (n%10)**2
        while div:
          sqSum += (div%10)**2
          div //= 10
          
        n = sqSum
        if sqSum in temp: return False
        temp += [sqSum]
        
      return True