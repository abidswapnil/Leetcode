class Solution(object):
  def bitwiseComplement(self, n):
    binary = bin(n)[2:]
    complement = int(''.join(str(int(not int(x))) for x in binary), 2)
    
    return complement
    
s = Solution()
print(s.bitwiseComplement(n = 7))