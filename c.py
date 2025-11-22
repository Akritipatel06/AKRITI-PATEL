# Input the integer n for which numbers are to be considered
n = int(input("Input a value of n: "))
# Input the integer l for which ith digit will be displayed
l_digit_index = int(input("Enter the digit index you wish to find: "))

digits_list = []
found_number = None

for i in range(1, n + 1):
    s_i = str(i)
    for digit_char in s_i:
        digits_list.append(int(digit_char))
        if len(digits_list) == l_digit_index:
            found_number = i
            break
    if found_number is not None:
        break

print(f"Digits list up to the {l_digit_index}th digit: {digits_list}")
if found_number is not None:
    print(f"The {l_digit_index}th digit is: {digits_list[l_digit_index - 1]}")
    print(f"The {l_digit_index}th digit is from the number: {found_number}")
else:
    print(f"Could not find the {l_digit_index}th digit within the numbers up to {n}.")