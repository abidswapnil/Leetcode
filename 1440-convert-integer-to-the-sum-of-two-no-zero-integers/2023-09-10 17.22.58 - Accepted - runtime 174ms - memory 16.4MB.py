class Solution:
  def getNoZeroIntegers(self, n: int) -> list[int]:
    arr = [i for i in range(1, n) if '0' not in str(i) ]
    
    j = 0
    while j < len(arr):
      diff = n - arr[j]
      
      if diff in arr:
        return [arr[j], diff]
      j +=1
      
    
s = Solution()
print(s.getNoZeroIntegers(n = 1010))