class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        lookup_dico = {};
        for i in range(len(nums)):
            num_index = lookup_dico.get(nums[i]);
            if (num_index != None):
                if (num_index != i): return True;
            lookup_dico[nums[i]] = i;
        return False;