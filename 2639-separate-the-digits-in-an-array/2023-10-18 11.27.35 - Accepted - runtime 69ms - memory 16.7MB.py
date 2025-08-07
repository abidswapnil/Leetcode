class Solution:
    def separateDigits(self, nums: List[int]) -> List[int]:
        return [int(y) for x in nums for y in list(str(x))]