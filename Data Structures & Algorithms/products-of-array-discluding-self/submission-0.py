class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zero_count = nums.count(0)
        if zero_count > 1:
            return [0] * len(nums)
        for i in nums:
            if i != 0:
                prod = prod * i
        output = []
        for i in range(len(nums)):
            if zero_count == 1:
                output.append(prod if nums[i] == 0 else 0)
            else:
                output.append(prod // nums[i])
        return output