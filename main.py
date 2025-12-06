import random
n = random.randint(1 ,10)
a = -1
guesses = 0
 
while(n!=a):
    a = int(input("Guess the Number Between ( 1 - 10 ): "))
    
    if(a > n):
        print(" Lower the Number Please !! ")

    elif(a<n):
        print("Highet NUmber please !!")
        
    guesses +=1
print(f"You Have Guess the number {n} correct in {guesses} attempts")

    