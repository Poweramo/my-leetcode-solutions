class Solution:
    def isPalindrome(self, x: int) -> bool:
        if (x < 0): return False;
        str_num = str(x);
        reversed_str_num = "";

        for char in str_num:
            reversed_str_num = char + reversed_str_num;

        if (reversed_str_num == str_num): return True;
        return False;