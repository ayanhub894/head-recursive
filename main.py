def head(n): 
    if n != 0:  
        head(n-1)
        print(n) 

number = int(input("Enter a number: ")) 
head(number)