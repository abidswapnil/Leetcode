class Solution:
    def clearStars(self, s: str) -> str:
      temp, ans = [], []
      hmap = defaultdict()
      
      for i in range(len(s)):
        if s[i] == '*': ans[hmap[heapq.heappop(temp)].pop()] = '0'
        else:
          heapq.heappush(temp, s[i])
          hmap[s[i]] = hmap.get(s[i], []) + [i]
        ans.append(s[i])
        
      return ''.join([x for x in ans if x.isalpha()])