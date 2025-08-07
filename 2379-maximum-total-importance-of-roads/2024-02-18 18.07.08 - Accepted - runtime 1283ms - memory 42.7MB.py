class Solution:
    def maximumImportance(self, n: int, roads: List[List[int]]) -> int:
      cities = [x for y in roads for x in y]
      cnt = Counter(cities)
      cities = sorted(cnt.keys(), key=lambda x: -cnt[x])
      
      weight, ans = defaultdict(), 0
      
      for c in cities:
        weight[c] = n
        n -= 1
      
      for r in roads:
        ans += weight[r[0]] + weight[r[1]]
        
      return ans