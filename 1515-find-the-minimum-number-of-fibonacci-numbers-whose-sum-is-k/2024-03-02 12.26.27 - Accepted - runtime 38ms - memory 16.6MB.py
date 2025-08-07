class Solution:
    def findMinFibonacciNumbers(self, k: int) -> int:
      ans, fib = 0, [0,1]
      while fib[-1] + fib[-2] <= k:
        fib += [fib[-1] + fib[-2]]
        
      for i in range(len(fib)-1, -1, -1):
        ans += 1
        if fib[i] == k:return ans
        else:
          if fib[i] <= k: k -= fib[i]
          else:ans -= 1