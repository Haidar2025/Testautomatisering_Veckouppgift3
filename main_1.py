# ===================================
# Veckouppgift 3 - Section 1
# Group Discussion - Code Analysis
# ===================================

print("="*60)
print("SECTION 1: Code Analysis - Predict Before Running!")
print("="*60)

# Exercise 1: What will be printed?
print("\n--- Exercise 1 ---")
print("Code: for i in range(5): print(i)")
print("Prediction: 0, 1, 2, 3, 4 (range starts at 0, stops before 5)")
print("\nActual output:")
for i in range(5):
    print(i)

# Exercise 2: What will be printed?
print("\n--- Exercise 2 ---")
print("Code: for i in range(1, 6): print(i)")
print("Prediction: 1, 2, 3, 4, 5 (starts at 1, stops before 6)")
print("\nActual output:")
for i in range(1, 6):
    print(i)

# Exercise 3: What is the sum?
print("\n--- Exercise 3 ---")
print("Code: sum = 0; for i in range(1, 11): sum += i; print(sum)")
print("Prediction: 1+2+3+4+5+6+7+8+9+10 = 55")
print("\nActual output:")
summa = 0
for i in range(1, 11):
    summa += i
print(summa)

# Exercise 4: What will be printed? (requires debugging to understand)
print("\n--- Exercise 4 ---")
print("Code: nested loop with conditional")
print("Prediction: Creates a diagonal pattern")
print("\nActual output:")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == y:
            s += "#"
        else:
            s += "."
    print(s)
print("Explanation: # appears at position y on each line")

# Exercise 5: What will be printed? Can you make it print "time"?
print("\n--- Exercise 5 ---")
print("Original code: word = 'timer'; print(word[0:4])")
print("Prediction: 'time' (slice from index 0 to 4, excluding 4)")
print("\nActual output:")
word = "timer"
print(word[0:4])
print("To get 'time', we can use: word[0:4] or word[:4] or word[:-1]")

# Exercise 6: What will be printed? Can you move the line one step to the right?
print("\n--- Exercise 6 ---")
print("Original code creates a diagonal line")
print("To move it right, change condition to: if x == y + 1")
print("\nOriginal output (diagonal):")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == y:
            s += "#"
        else:
            s += "."
    print(s)

print("\nModified output (moved right):")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == y + 1:  # Moved one step to the right
            s += "#"
        else:
            s += "."
    print(s)

print("\n" + "="*60)
print("Section 1 Complete! Discuss these patterns with your group.")
print("="*60)
