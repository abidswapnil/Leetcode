from typing import List

class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
      output = []
      diff = []
      for num in arr2:
        c = arr1.count(num)
        output.extend([num]*c)
        
      for n in arr1:
        if n not in arr2:
          diff.append(n)
      
      output.extend(sorted(diff))
      return output
      
    
s = Solution()
print(s.relativeSortArray(arr1 = [28,6,22,8,44,17], arr2 = [22,28,8,6]))
