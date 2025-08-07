class Solution:
    def findPeaks(self, mountain: List[int]) -> List[int]:
      i = 1
      stack = []
      while i < len(mountain) - 1:
        if mountain[i-1] < mountain[i] > mountain[i+1]:
          stack.append(i)
        i += 1
      return stack