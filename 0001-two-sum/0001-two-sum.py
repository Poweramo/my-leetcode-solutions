class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dico = {};
        sum_to_target_index_pair = [];

        for i in range(len(nums)):
            nums_dico[nums[i]] = i;

        for i in range(len(nums)):
            num = nums[i];
            diff = target - num;
            diff_index = nums_dico.get(diff);

            if (diff_index != None and diff_index != i):
                sum_to_target_index_pair.append(i);
                sum_to_target_index_pair.append(diff_index);
                return sum_to_target_index_pair;
