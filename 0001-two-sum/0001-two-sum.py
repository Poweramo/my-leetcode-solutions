class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        nums_dico = {};
        indices = [];

        for i in range(len(nums)):
            num = nums[i];
            nums_dico[num] = i;

        for i in range(len(nums)):
            num = nums[i];
            searched_num = target - num;
            if ((searched_num in nums_dico) and i != nums_dico[searched_num]):
                indices.extend([i, nums_dico[searched_num]]);
                break;

        return indices;