def palindrome(n):
    rem=0
    temp=n
    while n!=0:
        rem=rem*10+n%10
        n//=10
    if rem==temp:
        print("yes",temp,"is a palindrome")
    else:
        print("no",temp,"is not a palindrome")    
palindrome(123)
palindrome(121)