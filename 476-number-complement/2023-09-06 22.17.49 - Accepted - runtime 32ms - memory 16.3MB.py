class Solution:
  def findComplement(self, num: int) -> int:
    binary = bin(num)[2:]
    complement = int(''.join(str(int(not int(x))) for x in binary), 2)
    
    return complement

s = Solution()
print(s.findComplement(num=5))