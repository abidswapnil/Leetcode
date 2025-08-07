class Solution:
    def minimumRounds(self, tasks: List[int]) -> int:
      cnt, round = Counter(tasks), 0
      
      for k in cnt:
        if cnt[k] < 2:
          return -1
        elif cnt[k] > 3:
          while cnt[k] > 0:
            round += 1
            cnt[k] -= 3
        else:
          round += 1
        
      return round