class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        has_dup = {}
        for num in nums:
            if has_dup.get(num):
                return True
            else:
                has_dup[num] = True
        return False