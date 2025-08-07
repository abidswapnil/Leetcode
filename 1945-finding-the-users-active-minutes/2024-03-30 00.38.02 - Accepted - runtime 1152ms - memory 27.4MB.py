class Solution:
    def findingUsersActiveMinutes(self, logs: List[List[int]], k: int) -> List[int]:
      dic = defaultdict(list)
      res = [0]*k
      
      for i, l in logs:
        if i in dic:
          if l not in dic[i]: dic[i] += [l]
        else: dic[i] = [l]
        
      for k, v in dic.items():
        res[len(v)-1] += 1
        
      return res