# Veckouppgift 3 - Loops and Lists

## Topic: Loops (for/while) and Lists



## 📁 Project Structure

- **main_1.py** - Section 1: Code analysis and pattern prediction
- **main_2.py** - Section 2: Loop and list exercises
- **main_3.py** - Section 3: Receipt calculator (Kvittouträknaren)
- **main_4.py** - Section 4: ASCII art patterns with nested loops
- **main_5.py** - Section 5: Guess the number game
- **main_6.py** - Section 6: Todo list application

---

## 🚀 How to Run

### Section 1 - Code Analysis (No input required)
```powershell
python main_1.py
```
**What it does:**
- Demonstrates 6 different code patterns
- Predicts output before running
- Explains nested loops and string slicing

---

### Section 2 - Loops & Lists Practice (No input required)
```powershell
python main_2.py
```
**What it does:**
- Sum calculations with for and while loops
- List manipulation (append, insert, remove, sort, reverse)
- Demonstrates all common list methods

**Key concepts:**
- `range()` function
- List methods: `.append()`, `.insert()`, `.remove()`, `.index()`, `.sort()`, `.reverse()`
- `len()` function

---

### Section 3 - Receipt Calculator (Interactive)
```powershell
python main_3.py
```
**Features:**
- ✅ Version 1: Calculate total from multiple receipts
- ✅ Version 2: Split bill between multiple people
- ✅ Version 3: Add tip percentage (default 10%)
- ✅ Bonus: Error handling with try/except

**Test examples:**
```
How many: 2 people
Tip: 10%
Receipts: 25, 50, quit
→ Total: 82.5 kr (75 + 10% tip)
→ Per person: 41.25 kr
```

---

### Section 4 - Pattern Figures (No input required)
```powershell
python main_4.py
```
**What it does:**
- Creates 10 different ASCII art patterns (a-j)
- Demonstrates nested loop mastery
- Patterns include: diagonal, vertical, horizontal, borders, triangles, checkerboard, pyramid

**Sample output:**
```
Pattern a (Diagonal):     Pattern f (X):
#.......                  #......#
.#......                  .#....#.
..#.....                  ..#..#..
...#....                  ...##...
....#...                  ..#..#..
.....#..                  .#....#.
```

---

### Section 5 - Guess the Number Game (Interactive)
```powershell
python main_5.py
```
**Features:**
- Random number between 1-100
- Hints: "too high" or "too low"
- "It's getting hot!" when within 5 of the answer
- Tracks number of guesses
- Rating system based on performance

**Example gameplay:**
```
Guess: 50 → Too low!
Guess: 75 → Too high!
Guess: 62 → It's getting hot! Too low!
Guess: 65 → Correct! You did it in 4 guesses! 
```

---

### Section 6 - Todo List Application (Interactive)
```powershell
python main_6.py
```
**Features:**
- ✅ Version 1: Add and view tasks
- ✅ Version 2: Mark tasks as complete
- ✅ Version 3: Track completed tasks & restore them

**Menu:**
1. View todo list
2. Add new task
3. Mark as complete
4. View completed tasks
5. Restore completed task to todo
6. Exit

**Example usage:**
```
Choose: 2 → Add "Buy groceries"
Choose: 1 → View: 1. Buy groceries
Choose: 3 → Mark #1 as complete
Choose: 4 → Completed: ✓ Buy groceries
```

---

## Concepts Learned

### Loops:
- ✅ `for` loops with `range()`
- ✅ `while` loops
- ✅ Nested loops (loop inside loop)
- ✅ Loop control: `break`, `continue`
- ✅ Iterating over lists

### Lists:
- ✅ Creating lists: `[]`
- ✅ Accessing elements: `list[index]`
- ✅ Modifying: `.append()`, `.insert()`, `.remove()`
- ✅ Searching: `.index()`, `in` operator
- ✅ Sorting: `.sort()`, `.reverse()`
- ✅ List length: `len()`

### Other Skills:
- ✅ Input validation and error handling (`try/except`)
- ✅ String manipulation and concatenation
- ✅ Random numbers (`random.randint()`)
- ✅ Menu-driven applications
- ✅ Multi-version feature development

---

##  Testing Strategy

Each program has been tested with:
- **Edge cases** (empty lists, invalid input)
- **Boundary values** (min/max ranges)
- **Normal usage** (typical user scenarios)
- **Error conditions** (non-numeric input, out of range)

---

