n = input("Enter a word to check, weather it is palindrome or not :")
m = n[::-1]
if n == m:
    print ("True")
elif n == " ":
    print ("True (empty string)")
else:
    print ("false")
