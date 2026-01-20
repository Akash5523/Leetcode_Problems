class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MIN = -2**31
        INT_MAX = 2**31 - 1

        i = 0
        n = len(s)
        result = 0
        sign = 1

        #1 Remove empty spaces
        while i < n and s[i] == " ":
            i += 1
        
        #2 Check for signs
        if i < n and (s[i] == '+' or s[i] == '-'):
            sign = -1 if s[i] == '-' else 1
            i += 1

        #3 Loop over characters / read digits
        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord("0")

            #4 Check Overflow
            if result > (INT_MAX // 10) or (result == (INT_MAX // 10) and digit > (INT_MAX % 10)):
                return INT_MAX if sign == 1 else INT_MIN
            
            result = result * 10 + digit
            i += 1
        
        return result * sign
    
if __name__ == '__main__':
    inputString = input("Enter String: ")
    solution = Solution()
    output = solution.myAtoi(inputString)
    print(f"Converted Integers: {output}")