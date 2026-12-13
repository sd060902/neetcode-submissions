class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        listLength = len(nums)
        setLength = len(set(nums))

        if setLength < listLength:
            return True
        else:
            return False
        