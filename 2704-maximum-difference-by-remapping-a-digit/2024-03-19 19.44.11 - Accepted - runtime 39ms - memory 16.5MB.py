class Solution:
    def minMaxDifference(self, num: int) -> int:
      num = list(str(num))
      maxi = num.copy()
      i = 1
      dic = defaultdict()
      
      for j in range(len(num)):
        while i > 0 and num[j] < '9':
          dic[num[j]] = '9'
          i -= 1
        if num[j] in dic: maxi[j] = dic[num[j]]
      
      i = 1
      dic.clear()
      
      for j in range(len(num)):
        while i > 0 and num[j] > '0':
          dic[num[j]] = '0'
          i -= 1
        if num[j] in dic: num[j] = dic[num[j]]
      
      return int(''.join(maxi)) - int(''.join(num))