class Solution:
    def largestValsFromLabels(self, values: List[int], labels: List[int], numWanted: int, useLimit: int) -> int:
      dic = defaultdict()
      d = {label: useLimit for label in labels}
      for i in range(len(values)):
        dic[values[i]] = dic.get(values[i], []) + [labels[i]]
      
      values.sort(reverse=True)
      score, l, i = 0, 0, 0

      while l < numWanted and i < len(values):
        valLabel = dic[values[i]]
        curr_label = valLabel.pop(0)

        if d[curr_label]:
          score += values[i]
          d[curr_label] -= 1
          l += 1

        i += 1
        
      return score