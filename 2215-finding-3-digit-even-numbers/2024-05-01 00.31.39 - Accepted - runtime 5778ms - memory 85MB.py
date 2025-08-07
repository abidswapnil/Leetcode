class Solution:
    def findEvenNumbers(self, digits: List[int]) -> List[int]:
      perm = itertools.permutations(digits, 3)
      
      res = set()
      for tup in list(perm):
        x, y, z = tup
        if x and not z % 2:
            res.add(int(str(x)+str(y)+str(z)))
      
      return sorted(list(res))