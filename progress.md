# Progress log

## Dec 2, 2026 (Stage 1, Day 1)
- Setup done: Python 3.15, Git (configured), VS Code + Python extension
- Diagnostic: solved 5/5 with hints. Logic good, Python syntax weak (A-level pseudocode / C-Java habits)
- Learned: int(input()), range(start, stop), for-each loops, functions + return, dictionaries
- Next: CS50P Lecture 0 + Problem Set 0, first GitHub repo

## Dec 3: 
- about 2h. L0 quiz 4/5. PSet 0 done 5/5 (check50 + submitted, no AI). 
- Learned .replace(), string immutability, type errors, ^ vs **. First GitHub repo live (learning-python). 
- Weak: testing before saying "correct", reading errors and docs. Strong: built own loop logic, good why-questions.

## Dec 4: 
- about 2.5h. L1 (Conditionals) watched, quiz about 2.5/3 (fixed: or = at least one is true; if/elif = correctness, not just speed). 
- PSet 1 done 5/5 (check50 + submitted). 
- Learned .strip(), .startswith()/.endswith() from the docs, most specific condition first, spec beats assumptions (image/jpeg), float vs formatting (:.1f), DRY (single print after if/elif), modularity / single responsibility. 
- Weak: skipped naming review twice (sum shadows a built-in, inttime is a float), "idk" before trying. 
- Strong: said "correct" only after check50, valid pushback on x y z, worked out the p.m. rule after saying "idk".

## Dec 5 (Sat) – Stage 1, Week 1
- Meal time: a.m./p.m. + 12 o'clock edge cases, fixed list.split crash by reading the error
- CS50P Lecture 2 (loops) – quiz 3/3
- PSet 2: camelCase passed check50; refactored to isupper() + 2 branches
- Learned: decide expected output BEFORE running; names must match the type (inttime -> hours)
- Weak spot: skipping style feedback
- Next: rest of PSet 2 (1h cap Sun, finish Mon)

## Dec 6 (Sun)

- Rest day, but practiced Problem Set 2 for 1.5 hrs
- Solved Coke Machine, Just setting up my twttr, and Vanity Plates (hardest: checking that numbers only come at the end and the first one isn't 0)
- Learned `.isdigit()`, `.isalpha()`, `.isalnum()`, and that `in` on strings checks for substrings
- Learned guard clauses (return early, one rule per `if`) and DRY (don't repeat the same line in two branches)
- Python syntax fixes: `not` instead of `!`, `+= 1` instead of `++`, no `== True`
- Next: finish the rest of Set 2, and write solutions flat from the start instead of patching with flags

## Dec 7 (Mon)

- Studied 1.5–2 hrs (shorter, tired)
- Solved Nutrition Facts using a dictionary instead of 20 `match` cases, keeping data separate from logic
- Learned dict basics: key → value lookup, `in` checks keys, a missing key raises `KeyError`
- Watched Lecture 3: exceptions and `try`/`except`
- Learned `try`/`except` handles errors that would crash the program (like `ValueError`), while `if` still checks whether a valid value makes sense
- Next: Problem Set 3, combining `while True`, `try`/`except` and `if` for input validation

## Dec 8 (Tue)

- Studied 2–2.5 hrs on Problem Set 3 (hard, took several tries per problem)
- Solved Fuel Gauge, Felipe's Taqueria, Grocery List and Outdated
- Exceptions: a `try` only catches errors from lines inside it; named `except` over bare `except` (bare catches Ctrl+C too); catching several types with `except (A, B)`
- Found exception names by reading tracebacks: `ValueError`, `ZeroDivisionError`, `KeyError`, `EOFError`
- Loops: `continue` to reprompt, `break` to leave, every path must end in one of them
- Dicts: building one to count items (`d[key] = 1` adds a key), `sorted(d)` returns sorted keys
- New: `list.index()`, f-string formatting `:.2f` and `:02`
- Boundary testing (`<=` vs `<` at 1% / 99%)
- Next: Problem Set 4, aiming for fewer rewrites by planning structure before coding

## Dec 9 (Wed)

- Studied 1.5–2 hrs, watched Lecture 4 (Libraries, ~1h20m)
- Libraries: import reusable code and call its functions instead of writing from scratch or copy-pasting
- Module = one `.py` file (e.g. `random`), package = folder of modules installed with `pip` (e.g. `requests`), library = everyday word for either
- `sys.argv`: list of command-line arguments, all strings; `argv[0]` is the script name, `argv[1]` is the first argument
- APIs: rules for one program to request data from another; with `requests`, Python talks to the server directly and usually gets JSON back
- Set up Black Formatter in VS Code with format on save, to keep code in standard Python style automatically
- Learned `IndexError` (list position doesn't exist) vs `KeyError` (dict key doesn't exist)
- Next: Problem Set 4

## Dec 10 (Thu)

- ~1 hr, disrupted day. Problem Set 4: Emojize and Figlet done
- Learned named parameters (`language="alias"`), `random.choice()`, and that `len(sys.argv)` includes the script name
- Weak spot: skipped the spec's hints instead of reading them

## Dec 11 (Fri)

- ~3 hrs. Finished Problem Set 4: Adieu, Game, Professor, Bitcoin (6/6)
- Adieu: `inflect.engine()` first, then `p.join()` takes the whole list with no loop needed
- Game: check50 was green but a bad guess restarted the game; fixed with two separate loops, each with its own `try`. Lesson: run the manual tests too
- Professor was the hardest: `raise ValueError`, why functions should check their own input, and `for...else`
- Bitcoin was my first real API: JSON `[ ]` = list so loop it, `{ }` = dict so use the key directly; catch `KeyError` as well as `RequestException`
- Weak spot: small syntax mistakes (colons, quotes, brackets)
- Next: restructure Game with `main()`, then Problem Set 5 (unit tests)

## Dec 13 (Sun)

- Watched Lecture 5 (Unit Tests) and did the quiz
- `assert` checks that something is true and stops the program with an `AssertionError` if it isn't
- `pytest` runs test functions automatically and shows readable failures (which assert failed and the actual values), with no manual `try`/`except` needed
- Testing mindset: write tests that check functions before problems show up, instead of only fixing errors after they appear in the terminal
- Refactored Professor: kept `try` to only the risky line and moved the answer check into `try / except / else`
- Next: Problem Set 5 (writing tests for my own earlier programs)

## Dec 14 (Mon)

- ~2 hrs. Finished Problem Set 5: twttr, bank, plates, fuel (all tests)
- `assert` / `assert not` for functions that return booleans; `pytest.raises(ErrorType)` to check that errors are raised
- Raise errors in the function that detects the problem, catch them in `main` to reprompt; a function should only catch what it can actually fix
- Good test examples break exactly one rule; a test can be correct but useless if it still passes on broken code
- Break-testing: bug the code on purpose and check that a test fails
- `.lower()` returns a new string, so it must be saved (`greeting = greeting.lower()`)
- Next: Problem Set 6 (file I/O)

## Dec 15 (Tue)

- ~2 hrs, watched Lecture 6 (File I/O)
- Files let a program store data permanently, so it isn't lost and doesn't start from zero every run
- `open()` with `with` (closes the file automatically); reading line by line with `.rstrip()` and `.split(",")`
- Built a list of dicts from a file: one new dict per line, appended to the list
- `csv.reader` (rows as lists, access by position) vs `csv.DictReader` (rows as dicts, access by column name); `csv.writer` / `DictWriter` for writing
- Still a bit confusing: reader vs DictReader, which practice should fix
- Next: Problem Set 6

## Dec 16 (Wed)

- ~1.5–2 hrs. Problem Set 6: Lines of Code and Pizza Py done (2 of 4)
- Lines: check the file extension with `.endswith(".py")` (not just the last letter); flipping a condition flips `or` to `and` (De Morgan's law)
- Pizza: `csv.reader` gives rows as lists, `csv.DictReader` as dicts using the header as keys
- A reader hands out rows one at a time, so read everything inside the `with` block (via a loop or `list(...)`) before the file closes
- `tabulate`: list of lists with `headers="firstrow"`, list of dicts with `headers="keys"`; no need to know how it draws the grid, just call it (the point of libraries)
- Confusing at first: csv.reader and tabulate; better after practice
- Next: finish Problem Set 6 (scourgify, shirt)

## Dec 17 (Thu)

- Finished Problem Set 6: Scourgify and Shirt (4/4)
- Scourgify: `csv.DictReader` to read, `csv.DictWriter` with `writeheader()` / `writerow()` to write; split on `", "` and watch the order (last name comes first)
- Shirt: `os.path.splitext` for file extensions; Pillow `Image.open`, `ImageOps.fit` (resize and crop to the shirt's size), `paste(shirt, shirt)` (the second shirt is the mask), `save`
- Weak spot: error messages copied from earlier problems instead of matching the spec

## Dec 18 (Fri)

- ~2.5 hrs, finished Lecture 7 (Regular Expressions)
- Regex describes the pattern you expect instead of the exact text, so a program can validate, extract or clean up input it can't predict
- `^` = match must start at the beginning, `$` = must end at the end, `+` = 1 or more, `*` = 0 or more, `?` = 0 or 1, `\d` = any digit, `{3}` = exactly 3, `\.` = a literal dot
- Use raw strings (`r"..."`) for regex patterns
- Next: Problem Set 7

## Dec 20 (Sun)

- ~1.5 hrs, Problem Set 7: NUMB3RS and Watch on YouTube (2 done)
- NUMB3RS: regex for the shape (four groups of digits), Python for the values (0–255, no leading zeros). Regex is for shape, Python is for meaning
- Capturing groups `( )` with `.groups()` / `.group(1)`; `(?:...)` groups without capturing
- `re.search` finds the pattern anywhere, so no need to describe the text around it
- `$` also matches before a final newline; `re.fullmatch` checks the whole string, so I switched to it
- Watch: `s?` and `(?:www\.)?` for optional parts, `[^>]*` to skip attributes inside the tag, `[\w-]+` to capture the video ID
- Single quotes around a pattern that contains `"`
- Noted : `\d` also matches non-English digits; `[0-9]` is stricter
- Next: finish Problem Set 7 (um, working, response)

## Dec 21 (Mon)

- ~1.5–2 hrs. Problem Set 7: Working 9 to 5 and Regular, um, Regular Expressions done (4 of 5)
- Working: regex for the shape, a helper `to_24` to convert one time (DRY); 12 AM → 00, 12 PM → 12
- Optional regex groups return `None` when not matched
- `re.findall` returns every match as a list, so `len()` counts them; `fullmatch` can't count repetitions
- `\b` = word boundary: `um` counts, `yummy` / `album` don't
- `re.VERBOSE` to split a long pattern into commented lines; `[0-9]` instead of `\d` for ASCII digits only
- Next: Response Validation (last problem of Problem Set 7), then Lecture 8

## Dec 22 (Tue)

- Finished Problem Set 7 with Response Validation (5/5), using the `validators` library instead of regex (the spec banned `re`)
- `validators.email` returns `True` or a falsy `ValidationError` object; it returns, it doesn't raise
- Truthy vs falsy: `if` works with any value, not just `True`/`False`

## Dec 24 (Thu)

- ~3 hrs, watched all of Lecture 8 (Object-Oriented Programming) in one day instead of splitting it over two
- Class = blueprint, object = one specific thing built from it, with its own data
- `__init__` sets up an object's data; `self` is the object the method was called on
- `__str__` returns a readable string; Python calls it on `print()`, `str()` and f-strings
- `@property` + setter validates every assignment; store the value in `self._name` to avoid infinite recursion
- `@classmethod` receives `cls`, works on the class itself (shared data, alternative constructors)
- Inheritance: a subclass reuses the parent; `super().__init__(...)` runs the parent's setup first
- Next: Problem Set 8 (seasons, jar, shirtificate), writing 3 expected outputs as comments before coding

## Dec 27 (Sun)

- Finished Problem Set 8 with Shirtificate (3/3)
- fpdf2: `FPDF(orientation="P", format="A4")`, `add_page`, `set_font`, `cell`, `image`, `set_text_color`, `set_y`, `output`
- Centering: `x = (page width - object width) / 2`
- Drawing order matters: things drawn later sit on top
- Replaced magic numbers with named constants, calculated from each other where related (`IMAGE_Y = TOP_MARGIN + TITLE_HEIGHT`)
- Long names overflow off the page; the spec doesn't require handling it, so I left it
- A subclass like `Shirtificate(FPDF)` can override `header()`, which `add_page()` calls automatically

## Dec 28 (Mon)

- ~3 hrs, finished Lecture 9 (Et Cetera), the last lecture
- `set` (no duplicates), `global`, type hints and `mypy`, docstrings
- Unpacking with `*` and `**`; `*args` and `**kwargs` for any number of arguments
- `map`, `filter`, `enumerate`; list and dict comprehensions
- Generators with `yield`: values one at a time instead of building the whole list
- Next: CS50P final project

## Dec 29 (Tue)

- Lecture 9 quiz: list comprehension with a filter (`[n * n for n in numbers if n % 2 == 0]`)
- `*args` is a tuple of positional arguments, `**kwargs` a dict of named ones
- Generators: `yield` pauses and resumes; values made one at a time; can only be looped over once, no `len()` or indexing

## Dec 30 (Wed)

- Recursion: traced `factorial(3)`; a base case of `n == 1` never stops for `factorial(0)` and hits `RecursionError` after ~1000 calls
- `factorial(2.5)` silently returns a wrong answer, so validate with `isinstance`; `bool` is a subclass of `int`, so `True` passes that check
- Brainstormed final project ideas: study log tool, bank statement analyser, staff compliance tracker

## Jan 1 (Fri)

- Final project chosen: bank statement spending analyser, with demo data for privacy
- Found the tricky parts in the CSV (date format, lowercase names, commas in quotes, income rows)
- Made a 5-step plan and wrote expected cases for `parse_amount` and `categorise` before coding
- Learned `Decimal` for exact money, and `\b` with `re.escape` for keyword matching
- Next: step 1, reading the CSV