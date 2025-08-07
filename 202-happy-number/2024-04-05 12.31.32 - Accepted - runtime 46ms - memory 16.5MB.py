class Solution:
    def isHappy(self, n: int) -> bool:
      temp, sqSum = defaultdict(), 0

      while sqSum != 1:
        div = n // 10
        sqSum = (n%10)**2
        while div:
          sqSum += (div%10)**2
          div //= 10
          
        n = sqSum
        temp[sqSum] = temp.get(sqSum, 0) + 1
        if temp[sqSum] > 1: return False
        
      return True