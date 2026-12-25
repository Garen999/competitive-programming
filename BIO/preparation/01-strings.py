string = input("Enter a String ")

def is_palindrome(string):
    string = "".join(i for i in string if i.isalnum()).upper()
    return string == string[::-1]

print(is_palindrome(string))