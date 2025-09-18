def isPalindrome(valStr):
    return valStr == valStr[::-1]

def toBinaryIfNumber(value):
    if value.isdigit():
        return bin(int(value))[2:]  
    return None

value = input("Enter a value: ").strip()

input_palindrome = isPalindrome(value)
print(f"Input is a palindrome: {input_palindrome}")


binary_value = toBinaryIfNumber(value)

if binary_value:
    print(f"Binary equivalent: {binary_value}")
    binary_palindrome = isPalindrome(binary_value)
    print(f"Binary is a palindrome: {binary_palindrome}")
else:
    print("(No binary conversion since input is text)")