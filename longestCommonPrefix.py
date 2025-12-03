from typing import List

class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # prefix = strs[0]

        # for s in strs[1:]:
        #     while not s.startswith(prefix):
        #         prefix = prefix[:-1]
        #         if prefix == "":
        #             return ""
        
        # return prefix

        if not strs:
            return ""
        
        s1 = min(strs)
        s2 = max(strs)

        i = 0

        while i < len(s1) and i < len(s2) and s1[i] == s2[i]:
            i += 1

        return s1[:i]



if __name__ == '__main__':
    stringInput = input("Enter Strings separated by space: ")
    strs = stringInput.split()  # converts input into list
    
    solution = Solution()
    final_result = solution.longestCommonPrefix(strs)
    
    if final_result == "":
        print(f"No common prefix found.")
    else:
        print(f"Longest Common Prefix is: {final_result}")
