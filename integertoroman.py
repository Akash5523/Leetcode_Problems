class Solution:
    def intToRoman(self, num: int) -> str:
        roman_maps = [
            (1000, 'M'),
            (900, 'CM'),
            (500, 'D'),
            (400, 'CD'),
            (100, 'C'),
            (90, 'XC'),
            (50, 'L'),
            (40, 'XL'),
            (10, 'X'),
            (9, 'IX'),
            (5, 'V'),
            (4, 'IV'),
            (1, 'I')
        ]

        result = ""

        for value, symbol in roman_maps:
            while num >= value:
                result += symbol
                num -= value

        return result
    

if __name__ == '__main__':
    nums = int(input("Enter a Number: "))
    solution = Solution()
    final_result = solution.intToRoman(nums)
    print(f"Roman Number for {nums} is: {final_result}")