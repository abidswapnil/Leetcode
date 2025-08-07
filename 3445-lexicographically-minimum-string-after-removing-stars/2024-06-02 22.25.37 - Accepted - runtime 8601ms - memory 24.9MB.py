class Solution:
    def clearStars(self, s: str) -> str:
      temp = []
      ans = []
      hmap = defaultdict()

      for i in range(len(s)):
        if s[i] == '*':
          ans.append('0')
          c = heapq.heappop(temp)
          ans[hmap[c].pop()] = '0'
        else:
          ans.append(s[i])
          heapq.heappush(temp, s[i])
          hmap[s[i]] = hmap.get(s[i], []) + [i]

      return ''.join([x for x in ans if x.isalpha()])