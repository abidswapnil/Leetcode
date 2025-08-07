class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
      s = sorted(score, reverse=True)
      hmap = {s[j]: j + 1 for j in range(len(s))}
      for i in range(len(score)):
          if hmap[score[i]] == 1: score[i] = 'Gold Medal'
          elif hmap[score[i]] == 2: score[i] = 'Silver Medal'
          elif hmap[score[i]] == 3: score[i] = 'Bronze Medal'
          else: score[i] = str(hmap[score[i]])
      
      return score