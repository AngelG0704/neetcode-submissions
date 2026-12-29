class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}

        for i in range(len(nums)):
            leftover = target - nums[i]

            if leftover in hash_map:
                return [hash_map[leftover], i]
            else:
                hash_map[nums[i]] = i