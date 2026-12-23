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
            searched_num_index = nums_dico.get(searched_num);
            if (searched_num_index != None and i != searched_num_index):
                indices.extend([i, nums_dico[searched_num]]);
                break;

        return indices;