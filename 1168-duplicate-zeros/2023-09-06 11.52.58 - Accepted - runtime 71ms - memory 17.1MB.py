from typing import List


class Solution:
  def duplicateZeros(self, arr: List[int]) -> None:
    temp, i = 0, 0
    while i <= len(arr)-1:
      if not arr[i]:
        temp = arr[i]
        arr[i] = 0
        arr.insert(i+1, temp)
        arr.pop()
        i+=2
      else: i+=1
    print(arr)


s = Solution()
s.duplicateZeros(arr=[1,2,3])
