def reverse_string(s):

    if len(s) <= 1:
        return s
    
    return s[-1] + reverse_string(s[:-1])

text = input("Enter the text you want to reverse: ")
print("Original Text: ", text)
print("Reversed Text: ", reverse_string(text))
