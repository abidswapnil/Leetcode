class Solution:
    def maximumEvenSplit(self, finalSum: int) -> List[int]:
      if finalSum%2: return []
      res, i = [], 2

      while finalSum > 0:
        if finalSum < i: finalSum += res.pop()
        else:
          res += [i]
          finalSum -= i
          i += 2
      
      return res