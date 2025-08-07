class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
      w = [x[0] for x in matches]
      l = sorted([x[1] for x in matches])
      c = Counter(l)

      winner = sorted(list(set(w) - (set(w) & set(l))))
      losers = [x for x in c if c[x] == 1]
      
      return [winner, losers]