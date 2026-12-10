class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        map = dict()

        for i, num in enumerate(nums):
            map[num] = i 
        
        for op in operations:

            old = op[0]
            new = op[1]

            index = map[old]
            nums[index] = new 
            map.pop(old)
            map[new] = index

        return nums