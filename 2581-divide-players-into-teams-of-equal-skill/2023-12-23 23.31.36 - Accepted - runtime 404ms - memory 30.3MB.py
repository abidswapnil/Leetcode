class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
      skill.sort()
      res, prev = 0, None
      
      i, j = 0, len(skill)-1
      
      while i < j:
        summ = skill[i]+skill[j]
        if prev and prev != summ:
          return -1
        res += skill[i]*skill[j]
        prev = summ
        i += 1
        j -= 1

      return res  