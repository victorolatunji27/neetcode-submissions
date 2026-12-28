
'''
Understand:
    input: string
    output: boolean: true/false
    edge cases: odd number string, empty

Match/Approach:
    store reversed in new array/list -> compare 

Plan:
    1. create new list len(str)
    2. turn string to character array. 
    3. backwards loop through character array and append each character to the list
        a. for loop: len(range(str)) 
        b. i > 0, i--
        c. new[count] == old[i]
    3. compare the two lists and use .toList() to compare the two at the end 

Implement:
'''

class Solution:
    def isPalindrome(self, s: str) -> bool:
        #1
        char = [c.lower() for c in s if c.isascii() and c.isalnum()]
        reversed_list = []

        #2
        for idx in reversed(char):
            reversed_list.append(idx)

        #3
        return reversed_list == char

'''
Review:
1. alphanumeric. .isascii() and isalnum()
2. reversed the list
3. 

Evaluate:

time complexity: o(n) and space complexity o(n)
'''