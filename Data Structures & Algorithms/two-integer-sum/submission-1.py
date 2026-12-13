class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        target_map = {elem : i for i,elem in enumerate(nums)}

        for i,elem in enumerate(nums):
            target_elem = target - elem
            if target_elem in target_map and i != target_map.get(target_elem):
                return [i, target_map.get(target_elem)]