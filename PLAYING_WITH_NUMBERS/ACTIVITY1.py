number = int(input("Enter you Number : "))

store = number
reverse=int(0)

while(number>0):
    rem = (number%10)
    reverse = reverse*10 + rem
    number//=10

print("\nReversed number : ", reverse)

if(store==reverse):
    print("\nPalinfrome")
else:
    print("\nNot palindrome")