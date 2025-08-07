class Solution:
    def maximumGroups(self, grades: List[int]) -> int:
      grades.sort()
      l, ans, i, j = len(grades), 0, 0, 0
      
      while i < len(grades):
        if l - i >= j+1:
          ans += 1
          i += j + 1
        else:break
        j += 1
        
      return ans