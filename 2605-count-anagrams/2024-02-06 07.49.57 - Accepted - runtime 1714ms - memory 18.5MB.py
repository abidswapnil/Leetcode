class Solution:
    def countAnagrams(self, s: str) -> int:
      res, x = 1, 1
      for wrd in s.split():
        c = Counter(wrd)
        for k,v in c.items(): x *= math.factorial(v)
        res *= math.factorial(len(wrd))//x
        x = 1
      
      return res%(10**9+7)
          