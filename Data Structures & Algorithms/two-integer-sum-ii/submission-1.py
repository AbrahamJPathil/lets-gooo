class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        nums = {}

        for i, n in enumerate(numbers):
            req = target - n
            if n in nums:
                return [target-n, n]
            nums[req] = i

        return []
