class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        listNum = {}

        for i,k in enumerate(nums):
            
            remain = target - k

            if remain in listNum:
                return [listNum[remain], i]
            
            listNum[k] = i
                

        