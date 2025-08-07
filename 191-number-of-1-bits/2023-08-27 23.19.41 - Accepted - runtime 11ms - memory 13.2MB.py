class Solution(object):
  def hammingWeight(self, n):
    c = 0
    for i in str(bin(n)):
      if i == "1":
        c+=1
    return c
s = Solution()
print(s.hammingWeight(n = 88801001))