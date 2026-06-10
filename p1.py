a=int(input("enter a number:"))
if a%2==0:
	print(a,"is even")
else:
	print(a,"is odd")


a=input("enter a name")
if a==a[::-1]:
	print(a,"is palindrome")
else:
	print(a,"is not a palindrome")
