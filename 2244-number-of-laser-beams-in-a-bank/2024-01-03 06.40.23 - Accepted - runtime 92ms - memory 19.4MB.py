class Solution:
    def numberOfBeams(self, bank: List[str]) -> int:
      prev, res = None, 0
      sec_dev = [ro.count('1') for ro in bank if not not ro.count('1')]
      
      for n in sec_dev:
        if prev:
          res += prev*n
        prev = n
      
      return res