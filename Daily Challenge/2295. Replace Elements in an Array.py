class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        nums_dict = dict()
        for i in range(len(nums)):
            nums_dict[nums[i]] = i

        for i in range(len(operations)):
            a = operations[i][0]
            b = operations[i][1]

            ind = nums_dict[a]
            nums_dict[b] = ind
            nums_dict.pop(a)

        ans = [0] * len(nums)

        for key,val in nums_dict.items():
            ans[val] = key
        return ans
        
