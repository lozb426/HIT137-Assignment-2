# HIT137-Assignment-2
HIT137 Summer Semester 2026 – Group Assignment 2 DAN/EXT02

## Project Overview

This repository contains the collaborative development of
Assignment 2 for HIT137 using Python.

The assignment consists of two programming questions:

- Question 1: Text encryption, decryption and verification.
- Question 2: Mathematical expression tokenisation,
  recursive descent parsing, evaluation and file output.

## Team Members and Contributions

| Team Member | Name | Contributions |
|---|---|---|
| Member 1 | Leo | Question 1 – Initial encryption and decryption implementation, numerical character conversion, shift rules, input validation and removal of duplicated processing |
| Member 2 | Lauren | Question 2 – Tokenisation, recursive descent parsing and expression tree construction, peer review, regression testing, repository coordination and submission preparation |
| Member 3 | Jay | Question 2 – Expression evaluation, formatting, error handling, file processing, numerical precision improvements and integration |

GitHub branches, commits and pull requests have been used
to record individual contributions and collaborative development.

## Project Files

| File | Description |
|---|---|
| README.md | Project overview and team contributions |
| cipher.py | Question 1 Python program |
| raw_text.txt | Original supplied text for encryption |
| encrypted_text.txt | Generated encrypted text |
| decrypted_text.txt | Generated decrypted text |
| evaluator.py | Question 2 Python program |
| input.txt | Mathematical expressions for evaluation |
| output.txt | Generated mathematical expression results |
| sample_input.txt | Supplied sample mathematical expressions |
| sample_output.txt | Supplied expected mathematical expression output |

| test_evaluator.py | Automated evaluator testing script |
| github_link.txt | GitHub repository link for assignment submission |

## Running the Programs

### Question 1 – Encryption and Decryption

Run `python cipher.py`.

Enter two non-negative integer shift values when prompted.

The program automatically encrypts the original text,
decrypts the encrypted text using the same shift values,
and verifies that the decrypted file matches the original.

The supplied encrypted and decrypted outputs were generated
using shift1 = 1 and shift2 = 1.

### Question 2 – Mathematical Expression Evaluator

Run `python evaluator.py input.txt`.

The program reads each mathematical expression, generates
its tokens and expression tree, evaluates the expression,
and writes the results to output.txt.

To run the supplied sample expressions, use
`python evaluator.py sample_input.txt`.

## Implementation Assumptions

### Question 1

Characters wrap within their five individual character
groups to ensure that encryption is mathematically reversible.
This is the group's interpretation of the assignment's
wrapping requirements.

### Question 2

Non-whole-number results are rounded to four decimal places,
with unnecessary trailing zeros removed.

Decimal arithmetic is used during intermediate calculations
to reduce floating-point precision errors. Successful
evaluation results are returned as floats, in accordance
with the required interface.

## Testing and Verification

Both programs have undergone functional testing,
edge-case testing, peer review and final integrated testing.

| Testing Stage | Result |
|---|---|
| Question 1 regression testing | 17/17 passed |
| Question 2 numerical precision testing | 11/11 passed |
| Question 2 official sample testing | 7/7 passed |
| Question 2 parser and evaluator regression testing | 26/26 passed |
| Question 2 function interface and file handling | 13/13 passed |
| Final integrated testing | 5/5 passed |
| Total | 79/79 passed |

Final integrated testing confirmed that the committed
output files are consistent with both merged programs.

## Development Approach

Team members developed their allocated sections using
separate GitHub branches.

Peer review, debugging and testing were completed before
integrating the programs into the main branch through
GitHub pull requests.

## AI Assistance

ChatGPT was used by Lauren to assist with programming
concepts, debugging, code review, suggested corrections,
testing strategies and documentation.

Suggested changes were reviewed and tested before
being integrated into the repository.

## Project Status

- [x] GitHub repository created
- [x] Team responsibilities allocated
- [x] All team members added as collaborators
- [x] Shared data structures agreed
- [x] Question 1 completed
- [x] Question 2 tokenisation completed
- [x] Question 2 parsing completed
- [x] Question 2 evaluation completed
- [x] Code integration completed
- [x] Final testing and debugging completed
- [x] Both questions merged into main
- [ ] Assignment submitted
