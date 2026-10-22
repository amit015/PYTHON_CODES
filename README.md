# Python Basics

A collection of small Python programs and practice exercises created while
learning Python fundamentals. Each `.py` file focuses on one concept and can
be read and run independently.

## What this repository covers

- Variables, naming conventions, built-in data types, and type conversion
- Printing, f-strings, and escape sequences
- Arithmetic, comparison, and logical operators
- `if` / `elif` / `else` statements, including nested and conditional expressions
- `for` and `while` loops, `range()`, `break`, and `continue`
- Functions, parameters, default arguments, return values, lambda expressions,
  variable scope, and type annotations
- Strings and common string operations
- Lists, indexing, slicing, list methods, comprehensions, and nested lists
- Tuples and unpacking
- Sets and dictionaries
- Object identity, references, and shallow versus deep copies
- Small practice questions and a pattern-printing exercise

## Requirements

- Python 3.10 or newer. `annotations.py` uses the `int | str` type-union syntax,
  which requires Python 3.10+.
- No third-party packages are needed.

Check that Python is installed:

```powershell
py --version
```

## Running an example

Open PowerShell in the repository folder and run a file by name:

```powershell
py "hello.py"
```

For example, to try a list example:

```powershell
py "list_comprehension.py"
```

Some programs ask for keyboard input. Run those in a terminal and follow the
prompts. For instance:

```powershell
py "input_from_user.py"
```

Run one example at a time; these files are independent scripts, not one
combined application. File names containing spaces must be quoted in commands.

## File guide

### Getting started, values, and operators

| File | Concepts demonstrated |
| --- | --- |
| `hello.py` | First program and `print()` |
| `variables_data_types.py` | Variables, naming conventions, data types, `type()`, and formatted output |
| `type_conversion.py` | Explicit conversion from strings to integers |
| `arithmetic_operations.py` | Arithmetic operators, floor division, remainder, and exponentiation |
| `comparison_operations.py` | Equality, inequality, and ordering comparisons |
| `logical_operators.py` | `and`, `or`, and `not` |
| `escape_sequence.py` | Newline, tab, slash, and quote escape sequences |

### Decisions and branching

| File | Concepts demonstrated |
| --- | --- |
| `basic if else.py` | A basic `if` / `else` decision |
| `if elif else.py` | Multiple conditional branches |
| `nested if else.py` | A conditional inside another conditional |
| `ternary shorthand if.py` | Conditional expression (ternary shorthand) |

### Loops

| File | Concepts demonstrated |
| --- | --- |
| `for_loop.py` | `for`, `range()`, even-number checks, and counting backwards |
| `while_loop.py` | `while` loops and incrementing a counter |
| `break_continue.py` | Sentinel input, `break`, `continue`, and accumulating a sum |
| `pattern.py` | Nested loops and printing a number pattern |

### Functions

| File | Concepts demonstrated |
| --- | --- |
| `function.py` | Defining and calling a function; checking whether input is odd or even |
| `return_statement.py` | Returning a value from a function |
| `default_arguments.py` | Default, positional, and keyword arguments |
| `lambda_function.py` | A lambda expression compared with a regular function |
| `local vs global.py` | Local and global variable scope |
| `annotations.py` | Function parameter and return type annotations |

### Strings and collections

| File | Concepts demonstrated |
| --- | --- |
| `strings.py` | Counting, searching, splitting, joining, stripping, and converting between strings and lists |
| `list.py` | Creating lists, combining and repeating them, and accessing elements |
| `list methods.py` | Adding, removing, sorting, reversing, copying, and searching list items |
| `list_comprehension.py` | Building transformed and filtered lists with comprehensions |
| `list_enumerator.py` | Getting indexes and values with `enumerate()` |
| `list_for_loop.py` | Iterating over a list forwards and backwards |
| `list_membership_operators.py` | Checking list membership with `in` and `not in` |
| `list_slice_operation.py` | List slices, steps, and reverse slices |
| `list_sorted_sort.py` | Sorting with `sorted()` and the in-place `.sort()` method |
| `list_while_loop.py` | Index-based list iteration with a `while` loop |
| `nested lists.py` | Nested lists as a matrix and nested-loop traversal |
| `tuples.py` | Tuple creation, the single-item tuple syntax, and unpacking |
| `set.py` | Removing duplicates, membership checks, and set methods |
| `disctionary.py` | Creating and updating dictionaries, reading and deleting entries, iteration, and sorting nested data |

### References, copies, and practice

| File | Concepts demonstrated |
| --- | --- |
| `shallow deep copy.py` | Assignment and object identity, shallow copies, and deep copies of nested lists |
| `input_from_user.py` | Reading two numbers and displaying their sum |
| `practice_questions.py` | Cube, floor division, and remainder |
| `practice_question1.py` | Arithmetic operations on two user-provided numbers |
| `practice_question2.py` | Checking whether an input number is even or odd |
| `practice_question3.py` | Comparing an entered age with voting and senior-citizen thresholds |
| `practice_question4.py` | Calculating the total and average of three marks |

## Note about the scratch file

`tempCodeRunnerFile.py` appears to be an editor-generated scratch file rather
than a finished lesson. It is incomplete and currently fails to compile
(`break` is outside a loop), so it is not included in the runnable examples.

## Learning note

This repository is a beginner-focused collection of examples and exercises. It
provides practice with many core Python basics; it is not intended to cover
every Python feature or advanced topic.
