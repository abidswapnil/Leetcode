class Solution:
    def largestValsFromLabels(self, values: List[int], labels: List[int], numWanted: int, useLimit: int) -> int:
      tags = defaultdict()
      ll = {label: useLimit for label in labels}
      
      for i in range(len(values)):
        tags[values[i]] = tags.get(values[i], []) + [labels[i]]
      
      values.sort(reverse=True)
      score, l, i = 0, 0, 0

      while l < numWanted and i < len(values):
        curr_label = tags[values[i]].pop(0)
        if ll[curr_label]:
          score += values[i]
          ll[curr_label] -= 1
          l += 1
        i += 1
        
      return score