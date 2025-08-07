class Solution:
  def secondHighest(self, s: str) -> int:
    res = [int(x) for x in s if x.isdigit()]
    final = sorted(list(set(res)))
    final.remove(max(final)) if final else None
    return final[-1] if final else -1

s = Solution()
print(s.secondHighest(s = "dfa12321afd"))