# ===================================
# Veckouppgift 3 - Section 4
# Pattern Figures with Nested Loops
# ===================================

print("="*60)
print("SECTION 4: Pattern Figures (a-j)")
print("="*60)

# Pattern a: Diagonal line (original code)
print("\n--- Pattern a: Diagonal ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == y:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern b: Vertical line at position 3
print("\n--- Pattern b: Vertical line at x=3 ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == 3:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern c: Horizontal line at position 3
print("\n--- Pattern c: Horizontal line at y=3 ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if y == 3:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern d: Reverse diagonal
print("\n--- Pattern d: Reverse diagonal ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == 9 - y:  # Reverse diagonal formula
            s += "#"
        else:
            s += "."
    print(s)

# Pattern e: Border/frame
print("\n--- Pattern e: Border/Frame ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if y == 1 or y == 6 or x == 1 or x == 8:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern f: Cross (X)
print("\n--- Pattern f: Cross/X pattern ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x == y or x == 9 - y:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern g: Filled triangle (upper left)
print("\n--- Pattern g: Triangle (upper left) ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x <= y:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern h: Filled triangle (lower left)
print("\n--- Pattern h: Triangle (lower left) ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if x <= 7 - y:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern i: Checkerboard
print("\n--- Pattern i: Checkerboard ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        if (x + y) % 2 == 0:
            s += "#"
        else:
            s += "."
    print(s)

# Pattern j: Pyramid
print("\n--- Pattern j: Pyramid (centered) ---")
for y in range(1, 7):
    s = ""
    for x in range(1, 9):
        # Pyramid: centered, grows wider each row
        center = 4
        if x >= center - (y-1) and x <= center + (y-1):
            s += "#"
        else:
            s += "."
    print(s)

print("\n" + "="*60)
print("Section 4 Complete! Nested loop patterns mastered!")
print("Key concept: Changing the if-condition creates different patterns")
print("="*60)
