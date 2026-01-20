digits = "23"
phone = {"2": "abc", "3": "def"}
result = []

def backtrack(index: int, path: str):
    # This is where the "U-Turn" happens
    if index == len(digits):
        print(f"--- PATH COMPLETE: Found '{path}'. Appending and RETURNING ---")
        result.append(path)
        return

    # The current digit we are looking at
    current_digit = digits[index]
    letters = phone[current_digit]
    
    print(f"Level {index}: Anchor set to '{path}', exploring letters in '{letters}'")

    for ch in letters:
        print(f"  Adding '{ch}' to current path '{path}'")
        backtrack(index + 1, path + ch)
        print(f"Level {index}: Back from exploring '{ch}'. Current anchor is still '{path}'")

backtrack(0, "")
print("\nFinal Result:", result)