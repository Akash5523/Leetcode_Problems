class Solution:
    def romanToInt(self, s: str) -> int:
        roman_map = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        total = 0
        # i = 0

        # MCMXCIV
        for i in range(len(s) - 1):
            if roman_map[s[i]] < roman_map[s[i + 1]]:
                total -= roman_map[s[i]]
            else:
                total += roman_map[s[i]]
        
        total += roman_map[s[-1]]
        return total
        

if __name__ == '__main__':
    romanNum = input("Enter Roman Number: ")
    solution = Solution()
    final_result = solution.romanToInt(romanNum)
    print(f"Integer value for {romanNum} is: {final_result}")