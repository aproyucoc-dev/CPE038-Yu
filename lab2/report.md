# Lab 2 Report: Programming Paradigms

## Results

| Version | Places changed to add the class average |
| :--- | :--- |
| Procedural | Changed 1 function (`summary(records)`) and added ~4 lines to collect averages and print the class average. |
| Object-oriented | Changed 1 function (`summary(students)`) and added ~2 lines to compute and print `class_avg` using `student.average()`. |

## Analysis Questions

1. **Which version was easier to extend, and why?**  
   The object-oriented version (`oop.py`) was slightly easier to extend because each `Student` object already handles its own `average()` and `status()`. Adding the class average only needed one short line in `summary(students)` without changing how individual student averages or statuses are computed.

2. **Which version better shows objects with specialized roles? Point to the code.**  
   The object-oriented version (`oop.py`) better shows objects with specialized roles through `class Student`. Its `__init__` stores `sid` and `scores`, `average()` calculates the average score, and `status()` checks if the average is at least 75—keeping each student's data and behavior together.

## Reflection

### Problem Met and How It Was Solved
While setting up the files in the repository, I made sure the `lab2` folder contained both `procedural.py` and `oop.py` with matching line-by-line output. Running both scripts and checking the rounded averages and pass/fail status confirmed that both versions produced the exact same summary before adding the class average at the end.

### Reflection on Paradigms and Project Application
Comparing procedural and object-oriented code made it clearer how grouping data and methods inside a class helps organize behavior. For my mini-mart project, using objects or structured records for items, sales, and staff makes each part easier to read and update later without breaking unrelated logic.

## AI Usage Disclosure
AI was used to help organize and format the report draft and review explanations; all code and answers were checked and understood.
