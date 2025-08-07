class Solution:
    def fizzBuzz(self, n: int) -> List[str]:
      arr = [i for i in range(1, n+1)]
      
      ans = ''
      for i in range(len(arr)):
        if not arr[i]%3:
          ans += 'Fizz'
        if not arr[i]%5:
          ans += 'Buzz'
        if ans == '':
          ans += str(arr[i])
        
        arr[i] = ans
        ans = ''
      
      return arr