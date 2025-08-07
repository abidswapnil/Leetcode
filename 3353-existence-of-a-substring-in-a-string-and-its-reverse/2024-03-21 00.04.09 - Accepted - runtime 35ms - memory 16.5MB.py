class Solution:
    def isSubstringPresent(self, s: str) -> bool:
      dic = defaultdict()
      i, j = 0, len(s)-1

      while i < len(s) and j > 0:
        x = s[i]+s[i+1]
        y = s[j]+s[j-1]

        dic[x] = dic.get(x, 0) + 1
        dic[y] = dic.get(y, 0) + 1

        if dic[y] == 2 or dic[x] == 2: return True

        i += 1
        j -= 1

      return False 