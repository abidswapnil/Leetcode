class Solution:
    def mostVisited(self, n: int, rounds: List[int]) -> List[int]:
      s = {i:i+1 for i in range(1, n)}
      s[n] = 1
      
      prev, res, i = None, [], 0
      l = len(rounds)
      
      while i < l:
        if prev and s[prev] != rounds[i]:
            rounds.insert(i, s[prev])
        prev = rounds[i]
        l = len(rounds)
        i += 1
      
      c = Counter(rounds)
      mx = max(c.values())
      
      for k in c:
        if c[k] == mx:
          res.append(k)
          
      return sorted(res)