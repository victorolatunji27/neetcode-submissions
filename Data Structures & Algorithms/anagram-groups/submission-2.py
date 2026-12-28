from collections import defaultdict

'''
Understand:
    input: array of strings
    output: grouped tuples of anagrams
    edge cases: single character/string array -> returns input, empty returns empty

Match: 
return grouped dictionaries

Plan:
    1. create an empty dictionary called groups
    2. establish an empty/blank key 
    3. increment each index of the key according to the word in the string array (for loop)
    4. find matches and append the match to the group dictionary (for loop)
    5. return the dictionary

Implement:
'''
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #1
        groups = defaultdict(list)

        #2-3
        for word in strs:
            #matching process for characters in the word
            count = [0] * 26
            for char in word:
                count[ord(char) - ord("a")] += 1

            key = tuple(count)
            groups[key].append(word)
        
        #4
        return list(groups.values())

  
'''
Review:


Evaluate:
'''

