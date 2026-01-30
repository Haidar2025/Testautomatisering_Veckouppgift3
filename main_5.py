# ===================================
# Veckouppgift 3 - Section 5
# Guess the Number Game (Version 2)
# ===================================

import random

print("="*60)
print("Välkommen till Gissa Talet!")
print("="*60)
print("Jag tänker på ett tal mellan 1 och 100.")
print("Kan du gissa vilket det är?\n")

# Generate secret number
secret = random.randint(1, 100)

# Initialize guess counter
antal_gissningar = 0

# Game loop
while True:
    # Get guess from user
    gissning_input = input("Gissa: ")
    
    # Validate input
    try:
        gissning = int(gissning_input)
    except ValueError:
        print("⚠️  Skriv ett heltal mellan 1 och 100!")
        continue
    
    # Increment counter
    antal_gissningar += 1
    
    # Check if guess is correct
    if gissning == secret:
        print("🎉 Det är rätt!!")
        print("Du gjorde det på " + str(antal_gissningar) + " gissningar.")
        break
    elif gissning < secret:
        # Check if close (Version 2)
        differens = secret - gissning
        if differens <= 5:
            print("🔥 Nej, det är för lågt! Men nu börjar det brännas!")
        else:
            print("❄️  Nej, det är för lågt!")
    else:  # gissning > secret
        # Check if close (Version 2)
        differens = gissning - secret
        if differens <= 5:
            print("🔥 Nej, det är för högt! Men nu börjar det brännas!")
        else:
            print("❄️  Nej, det är för högt!")

print("\n" + "="*60)
print("Tack för att du spelade!")
print("="*60)

# Game statistics
print("\n--- Spelstatistik ---")
print("Hemligt tal: " + str(secret))
print("Antal gissningar: " + str(antal_gissningar))
if antal_gissningar <= 5:
    print("Betyg: Utmärkt! 🌟🌟🌟")
elif antal_gissningar <= 10:
    print("Betyg: Bra jobbat! 🌟🌟")
else:
    print("Betyg: Du klarade det! 🌟")
