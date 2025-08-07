class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
      def isNum(num):
        div = num
        while div:
          mod = div % 10
          if not mod or num % mod: return False
          div //= 10
        return True
      
      ans = []
      for i in range(left, right+1):
        if isNum(i): ans.append(i)
      
      return ans
