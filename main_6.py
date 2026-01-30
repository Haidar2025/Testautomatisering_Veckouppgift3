# ===================================
# Veckouppgift 3 - Section 6
# Todo List Application (Complete Version 3)
# ===================================

print("="*60)
print("** Todo List Extravaganza **")
print("="*60)

# Initialize lists
todo_list = []
completed_list = []

# Main loop
while True:
    print("\n" + "-"*60)
    print("MENY:")
    print("1. Se innehållet i din lista")
    print("2. Lägga till nya punkter i din lista")
    print("3. Markera som klar")
    print("4. Se färdiga uppgifter")
    print("5. Återställ en färdig uppgift till todo-listan")
    print("6. Avsluta")
    print("-"*60)
    
    val = input("Välj ett alternativ: ")
    
    if val == "1":
        # Show todo list
        print("\n--- DIN TODO-LISTA ---")
        if len(todo_list) == 0:
            print("Din lista är tom.")
        else:
            for i in range(len(todo_list)):
                print(str(i + 1) + ". " + todo_list[i])
    
    elif val == "2":
        # Add new item
        ny_sak = input("Skriv in en ny sak du måste komma ihåg att göra: ")
        todo_list.append(ny_sak)
        print("Ok, lade till \"" + ny_sak + "\" i listan.")
    
    elif val == "3":
        # Mark as complete (Version 2)
        if len(todo_list) == 0:
            print("Din lista är tom. Ingenting att markera som klart!")
        else:
            print("\n--- DIN TODO-LISTA ---")
            for i in range(len(todo_list)):
                print(str(i + 1) + ". " + todo_list[i])
            
            try:
                nummer = input("\nVilken uppgift är du färdig med? (ange nummer): ")
                nummer = int(nummer)
                
                if nummer < 1 or nummer > len(todo_list):
                    print("Ogiltigt nummer!")
                else:
                    # Move to completed list (Version 3)
                    fardig_sak = todo_list[nummer - 1]
                    completed_list.append(fardig_sak)
                    todo_list.remove(fardig_sak)
                    print("Bra jobbat! \"" + fardig_sak + "\" är nu klar! 🎉")
            except ValueError:
                print("Skriv in ett nummer!")
    
    elif val == "4":
        # Show completed list (Version 3)
        print("\n--- FÄRDIGA UPPGIFTER ---")
        if len(completed_list) == 0:
            print("Du har inte bockat av några uppgifter än.")
        else:
            for i in range(len(completed_list)):
                print("✓ " + completed_list[i])
            print("\nTotalt: " + str(len(completed_list)) + " färdiga uppgifter!")
    
    elif val == "5":
        # Move back to todo list (Version 3)
        if len(completed_list) == 0:
            print("Inga färdiga uppgifter att återställa.")
        else:
            print("\n--- FÄRDIGA UPPGIFTER ---")
            for i in range(len(completed_list)):
                print(str(i + 1) + ". " + completed_list[i])
            
            try:
                nummer = input("\nVilken uppgift vill du lägga tillbaka? (ange nummer): ")
                nummer = int(nummer)
                
                if nummer < 1 or nummer > len(completed_list):
                    print("Ogiltigt nummer!")
                else:
                    atersta_sak = completed_list[nummer - 1]
                    todo_list.append(atersta_sak)
                    completed_list.remove(atersta_sak)
                    print("\"" + atersta_sak + "\" är tillbaka i todo-listan.")
            except ValueError:
                print("Skriv in ett nummer!")
    
    elif val == "6":
        # Exit
        print("\n" + "="*60)
        print("Tack för att du använder Todo List Extravaganza!")
        print("Sammanfattning:")
        print("  Kvar att göra: " + str(len(todo_list)))
        print("  Färdiga: " + str(len(completed_list)))
        print("="*60)
        break
    
    else:
        print("Ogiltigt val! Välj 1-6.")

print("\nHa en produktiv dag! ")
