from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        num_map = {
            "2" : "abc",
            "3" : "def",
            "4" : "ghi",
            "5" : "jkl",
            "6" : "mno",
            "7" : "pqrs",
            "8" : "tuv",
            "9" : "wxyz"
        }

        result = []

        def backtrack(index: int, path: str):
            if index == len(digits):
                result.append(path)
                return
            
            for ch in num_map[digits[index]]:
                backtrack(index + 1, path + ch)
            
        backtrack(0, "")
        return result

if __name__ == '__main__':
    getString = input("Enter Key: ")
    solution = Solution()
    final_result = solution.letterCombinations(getString)
    print(f"{final_result}")