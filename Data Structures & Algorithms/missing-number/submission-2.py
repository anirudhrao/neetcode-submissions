class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        i = 1
        nums.sort()
        for num in nums:
            if i - num != 1:
                return i-1
            i += 1
        return i-1