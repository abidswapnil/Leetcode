class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
      i, j = 0, 0
      
      ans = []
      while i < len(firstList) and j < len(secondList):
        lo1, hi1 = firstList[i]
        lo2, hi2 = secondList[j]
        left, right = max(lo1, lo2), min(hi1, hi2)
        
        if left <= right: ans.append([left, right])
        
        if hi2 > hi1: i += 1
        else: j += 1


      return ans