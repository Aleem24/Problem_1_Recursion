def reverse_number(n, rev=0):

    if n == 0:
        return rev

    rev = (rev * 10) + (n % 10)

    return reverse_number(n // 10, rev)

num = int(input("Enter the number you want to reverse: "))

print("Original Number: ",num)
print("Reversed Number: ", reverse_number(num))