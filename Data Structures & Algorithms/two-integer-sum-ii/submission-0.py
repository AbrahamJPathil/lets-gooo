class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = {}

        for i, n in enumerate(numbers):
            req = target - n
            if req in nums:
                return [nums[req], i]
            nums[req] = i

        return []
