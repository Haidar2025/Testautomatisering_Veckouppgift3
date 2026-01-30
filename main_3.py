# ===================================
# Veckouppgift 3 - Section 3
# Receipt Calculator (Kvittouträknaren)
# Complete Version 3
# ===================================

print("="*60)
print("Välkommen till Kvittokompis!")
print("="*60)

# Ask how many people
antal_personer = input("\nHur många är ni? ")
antal_personer = int(antal_personer)

# Ask for tip percentage (optional)
dricks_input = input("Hur många procent dricks vill ni lägga på? (tryck Enter för 10%): ")
if dricks_input == "":
    dricks_procent = 10  # Default 10%
    print("Använder standarddricks: 10%")
else:
    dricks_procent = float(dricks_input)

print("\nAvsluta genom att skriva: quit eller avsluta")

# Initialize variables
summa = 0
belopp_lista = []

# Loop to collect receipts
while True:
    belopp_input = input("Skriv in ett belopp: ")
    
    # Check if user wants to quit
    if belopp_input.lower() == "quit" or belopp_input.lower() == "avsluta":
        break
    
    # Try to convert to number (nice to have: error handling)
    try:
        belopp = float(belopp_input)
        summa += belopp
        belopp_lista.append(belopp)
    except ValueError:
        print("⚠️  Ogiltigt värde! Skriv ett tal eller 'quit' för att avsluta.")

# Calculate tip
dricks_belopp = summa * dricks_procent / 100
total_med_dricks = summa + dricks_belopp

# Calculate per person
per_person = total_med_dricks / antal_personer

# Display results
print("\n" + "="*60)
print("KVITTO")
print("="*60)
print("Dina belopp: " + str(belopp_lista))
print("\nSubtotal (utan dricks): " + str(summa) + " kr")
print("Dricks (" + str(dricks_procent) + "%): " + str(dricks_belopp) + " kr")
print("-" * 60)
print("TOTALT: " + str(total_med_dricks) + " kr")
print("\nAntal personer: " + str(antal_personer))
print("Per person: " + str(round(per_person, 2)) + " kr")
print("="*60)
print("Välkommen åter!")

# Version breakdown explanation
print("\n" + "="*60)
print("Version Features:")
print("="*60)
print("✓ Version 1: Basic sum calculation with quit command")
print("✓ Version 2: Split bill between multiple people")
print("✓ Version 3: Add tip percentage (default 10%)")
print("✓ Nice to have: Error handling with try/except")
print("="*60)
