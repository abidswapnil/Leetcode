class Solution:
  def sumOddLengthSubarrays(self, arr: list[int]) -> int:
    l = len(arr)
    suum, j = 0,0
    for i in range(1,l+1):
      if i % 2!= 0:
        while j+i <= len(arr):
          suum += sum(arr[j:j+i])
          j +=1
        j = 0
    return suum

s = Solution()
print(s.sumOddLengthSubarrays(arr = [10,11,12]))