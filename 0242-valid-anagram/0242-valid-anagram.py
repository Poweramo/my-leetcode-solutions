class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        difference_dico = {};

        for char in s:
            char_occurence = difference_dico.get(char);

            if (char_occurence == None):
                difference_dico[char] = 1;
            else:
                difference_dico[char] = char_occurence + 1;

        for char in t:
            char_occurence = difference_dico.get(char);

            if (char_occurence == None): return False;
            difference_dico[char] = char_occurence - 1;

        for key in difference_dico:
            if (difference_dico[key] != 0): return False;

        return True;