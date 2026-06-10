import random
print("Start small. Ship something.")
print("You have incorrect guessing limit 6...")

a = ['A', 'P', 'P', 'L', 'E']
display = ['_', '_', '_', '_', '_']

c = 0


while c < 6:
    print("\n--- Current State ---")

    print(" ".join(display)) 
    
    char = input("Guess a Letter (in Capital Letter) : ")
    
    if char in a:
        print("Founding...")
        print("Yes Found")
        
        for index, letter in enumerate(a):
            if letter == char:
                display[index] = char
                
        if '_' not in display:
            print("\nCongratulations! You found the word!")
            print("The word is:", "".join(display))
            break
            
    else:
        print("Founding...")
        print("Not Found !!")
        c = c + 1
        d = 6 - c
        print("You have guessing limit only", d, "times")
        
        if d == 0:
            print("\nGame Over! You've run out of chances.")
            print("The word is: APPLE")
            break
