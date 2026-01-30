# ===================================
# Veckouppgift 3 - Section 2
# Practice Loops and Lists
# ===================================

print("="*60)
print("SECTION 2: Practice Loops and Lists")
print("="*60)

# Exercise 1a: Complete the code - Sum of 1 to 10
print("\n--- Exercise 1a: Sum of 1 to 10 ---")
answer = 0
for i in range(1, 11):  # range(1, 11) gives 1,2,3...10
    answer += i
print("Summan av talen 1 till 10 är: " + str(answer))
print("Rätt svar: 55 ✓")

# Exercise 1b: Sum of 1 to 100
print("\n--- Exercise 1b: Sum of 1 to 100 ---")
summa = 0
for i in range(1, 101):  # 1 to 100 inclusive
    summa += i
print("Summan av talen 1 till 100 är: " + str(summa))
print("Rätt svar: 5050 ✓")

# Exercise 1c: Same with while-loop
print("\n--- Exercise 1c: Sum of 1 to 100 with while-loop ---")
summa = 0
i = 1
while i <= 100:
    summa += i
    i += 1
print("Summan av talen 1 till 100 är: " + str(summa))
print("Samma resultat med while-loop: 5050 ✓")

# Exercise 2: Sum of list elements
print("\n--- Exercise 2: Sum of list elements ---")
numbers = [1, -2, 3, -2, 4, -3]
summa = 0
for num in numbers:
    summa += num
print("Listan: " + str(numbers))
print("Summan av elementen: " + str(summa))
print("Beräkning: 1 + (-2) + 3 + (-2) + 4 + (-3) = 1")

# Exercise 3: List manipulation
print("\n--- Exercise 3: List Manipulation ---")

# 3a: Create a list of 4 movie names
print("\n3a: Skapa en lista med fyra filmer")
filmer = ["Inception", "The Matrix", "Interstellar", "The Prestige"]
print("Min filmlista: " + str(filmer))

# 3b: Add "Fellowship of the ring" at the end
print("\n3b: Lägg till 'Fellowship of the ring' sist")
filmer.append("Fellowship of the ring")
print("Efter append: " + str(filmer))

# 3c: Add "The two towers" at the beginning (index 0)
print("\n3c: Lägg till 'The two towers' först (index 0)")
filmer.insert(0, "The two towers")
print("Efter insert: " + str(filmer))

# 3d: Find the index of "Fellowship of the ring"
print("\n3d: Hitta index för 'Fellowship of the ring'")
index = filmer.index("Fellowship of the ring")
print("Index för 'Fellowship of the ring': " + str(index))

# 3e: Remove another movie and check if Fellowship changed index
print("\n3e: Ta bort en annan film och kolla om Fellowship ändrade index")
filmer.remove("Inception")
print("Tog bort 'Inception': " + str(filmer))
new_index = filmer.index("Fellowship of the ring")
print("Nytt index för 'Fellowship of the ring': " + str(new_index))
if new_index != index:
    print("Ja, indexet ändrades från " + str(index) + " till " + str(new_index))
else:
    print("Nej, indexet är fortfarande " + str(index))

# 3f: Find the length of the list
print("\n3f: Ta reda på hur lång listan är")
langd = len(filmer)
print("Listans längd: " + str(langd) + " filmer")

# 3g: Reverse the list
print("\n3g: Vänd listan baklänges")
filmer.reverse()
print("Baklänges: " + str(filmer))

# 3h: Sort the list alphabetically
print("\n3h: Sortera listan alfabetiskt")
filmer.sort()
print("Sorterad: " + str(filmer))

print("\n" + "="*60)
print("Section 2 Complete! List methods practiced:")
print("  - append(), insert(), remove(), index()")
print("  - len(), reverse(), sort()")
print("="*60)
