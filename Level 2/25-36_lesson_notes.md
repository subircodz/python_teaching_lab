# Sessions 25-36: Statistics and Data Analysis

> **Content status:** Session 25 is based on a partial slide inspection. Sessions 26-36 are curriculum-aligned teaching drafts based on the known lesson titles. Their original slides have not been inspected. The draft outlines below are preparation plans, not extracted slide summaries.

## Session 25: Basics of Statistics

**Status:** Partial slide inspection. Only slides 2-10 were inspected from a 50-slide presentation. Slides 11-50 remain unverified.

### Concepts confirmed from the inspected slides

- Mean: average of a set of values.
- Median: middle value after sorting the values.
- Mode: most frequent value.
- Probability: likelihood of an event.
- Variance: measure of how spread out values are.
- Standard deviation: square root of variance.
- Arithmetic mean using Python's `statistics.mean()`.

### Confirmed mean formula

`mean = sum of observations / number of observations`

For 2, 3, 4, 5, 6:

`mean = (2 + 3 + 4 + 5 + 6) / 5 = 4`

### Confirmed Python examples

~~~python
import statistics

values = [2, 3, 4, 5, 6]
print(statistics.mean(values))
~~~

~~~python
from statistics import mean

values = [2, 3, 4, 5, 6]
print(mean(values))
~~~

### Suggested teaching preparation for the remaining named concepts

The presentation was noted to continue with Median, Mode, Probability, Variance, and Standard Deviation, but their slide explanations and examples were not extracted. Prepare and verify separate examples for these concepts before teaching them.

- Median: sort values and find the middle. For an even number of values, average the two middle values.
- Mode: identify the value or values that occur most often.
- Probability: introduce outcomes, favourable outcomes, and total equally likely outcomes.
- Variance: explain how far values tend to spread from the mean. State clearly whether an example uses population variance or sample variance.
- Standard deviation: explain it as the square root of variance and as a measure of spread in the original unit of the data.

Useful Python functions to investigate and demonstrate include `statistics.median()`, `statistics.mode()`, `statistics.multimode()`, `statistics.pvariance()`, `statistics.variance()`, `statistics.pstdev()`, and `statistics.stdev()`. Explain the difference between population and sample calculations before using the last four functions.

### Preparation check

A learner should be able to calculate mean, median, and mode for a small dataset, explain what probability represents, and describe what variance and standard deviation tell us about data.

---

## Session 26: Probability and Dealing with Data

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Connect basic probability with simple datasets and use Python to calculate or explore outcomes.

### Topics to prepare

- Outcomes and sample spaces.
- Favourable outcomes and total possible outcomes.
- Theoretical probability for equally likely outcomes.
- Experimental probability based on observed results.
- Representing observations in lists or a small table.
- Comparing an expected probability with results from repeated trials.
- Basic data summaries that help describe observations.

### Example idea

Simulate repeated coin tosses with Python's `random` module. Count heads and tails, calculate the observed proportion, and compare it with the theoretical probability of one half.

### Expected learner skill

Explain the difference between theoretical and experimental probability and calculate a simple probability from clearly stated outcomes.

### Caution

The exact probability topics and datasets in the original lesson are not known. Confirm the original scope before treating this outline as a match.

---

## Session 27: Accessing and Modifying Data in Series

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Introduce a pandas Series as a one-dimensional labelled collection of data.

### Topics to prepare

- Creating a Series from a list.
- Understanding values and index labels.
- Accessing values by label and position.
- Selecting more than one value.
- Updating an existing value.
- Adding a new labelled value.
- Checking basic Series properties such as `index`, `values`, `dtype`, and `shape`.

### Example idea

Create a Series containing marks for students, using student names as index labels. Read one student's mark, select a few students, and update one mark.

### Expected learner skill

Create a Series, read selected values, and make a simple update without confusing index labels with integer positions.

### Caution

Teach label-based and position-based selection carefully. The exact indexing methods and depth expected in the original lesson are not yet known.

---

## Session 28: Accessing and Modifying Data in Dataframe

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Work with a pandas DataFrame as a two-dimensional table of rows and columns.

### Topics to prepare

- Creating a DataFrame from a dictionary.
- Understanding rows, columns, and index.
- Selecting one column and multiple columns.
- Selecting rows with `loc` and `iloc`.
- Reading a cell using row and column selection.
- Updating a cell or a complete column.
- Checking `head()`, `tail()`, `shape`, `columns`, and `dtypes`.

### Example idea

Create a student DataFrame with name, age, and marks. Display selected columns, select one student's row, and update a mark.

### Expected learner skill

Read and update selected DataFrame data using clear row and column references.

### Caution

Do not treat `loc` and `iloc` as interchangeable. Explain label selection versus integer-position selection.

---

## Session 29: Adding and Removing Rows and Columns

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Change a DataFrame's structure by adding or removing rows and columns.

### Topics to prepare

- Add a new column using assignment.
- Create a calculated column from existing columns.
- Add a row using a suitable pandas method.
- Remove a column with `drop()`.
- Remove rows using index labels.
- Understand the meaning of `axis`.
- Understand whether an operation returns a new DataFrame or changes an object.

### Example idea

Start with a student DataFrame. Add a total or grade column, add one student record, and remove an unwanted column.

### Expected learner skill

Add and remove rows and columns while checking the resulting DataFrame.

### Caution

Explain `axis=0` for rows and `axis=1` for columns when using `drop()`. Avoid teaching outdated patterns without checking the pandas version.

---

## Session 30: Dealing with Missing Data

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Identify and handle missing values in a DataFrame.

### Topics to prepare

- What missing data means.
- How missing values appear in pandas.
- Detect missing values with `isna()` and `notna()`.
- Count missing values by column.
- Remove missing rows or columns with `dropna()`.
- Fill missing values with `fillna()`.
- Choose a suitable replacement based on the meaning of the column.
- Understand why blindly filling every missing value with zero can be misleading.

### Example idea

Create a marks DataFrame with a few missing entries. Find missing values, count them, and compare dropping rows with filling values.

### Expected learner skill

Find missing values and justify a basic handling choice.

### Caution

Do not assume that zero, the mean, or any other replacement is always correct. The right choice depends on what the data represents.

---

## Session 31: Combining Data Frames

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Combine data stored in separate DataFrames.

### Topics to prepare

- Why datasets are sometimes stored in separate tables.
- Concatenate DataFrames vertically and horizontally.
- Understand matching column names and indexes.
- Combine related tables using a common key.
- Introduce `merge()` and common join types if they are within the confirmed course scope.
- Inspect the output for duplicated or missing records.

### Example idea

Keep student details and student marks in separate DataFrames. Combine them using a shared student ID.

### Expected learner skill

Choose a suitable way to combine two small DataFrames and explain which columns or keys connect them.

### Caution

Concatenation and merging solve different problems. Do not present them as the same operation.

---

## Session 32: Special In-built Functions

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Use built-in pandas operations to inspect, summarize, and transform data.

### Topics to prepare

Potential functions and methods to verify against the original scope:

- `sum()`, `min()`, `max()`, `mean()`, and `median()`.
- `count()` and `value_counts()`.
- `sort_values()` and `sort_index()`.
- `unique()) and `nunique()`.
- `describe()), `info()), and `head()`.

### Example idea

Use a small marks dataset to find the average, highest mark, number of records, unique grades, and sorted results.

### Expected learner skill

Select a suitable built-in operation for a simple data question and interpret its result.

### Caution

This list is a proposed preparation list, not a verified list of functions from the original slides.

---

## Session 33: Custom Functions

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Write reusable Python functions to process data.

### Topics to prepare

- Define a function with `def`.
- Pass a value or a Series/DataFrame column into a function.
- Return a calculated result.
- Apply a custom function to a Series or DataFrame column with `apply()`, if within scope.
- Compare a custom function with an available built-in method.
- Handle simple invalid or unexpected values.

### Example idea

Write a function that converts a numeric mark into a grade. Test it with individual values, then apply it to a marks column.

### Expected learner skill

Write a function with a clear input and return value, then use it to process more than one record.

### Caution

Keep the first function independent of pandas. Introduce applying it to a Series only after the function itself is understood.

---

## Session 34: Grouping Data

**Status:** Teaching outline drafted from the title. Original slides not inspected.

### Learning focus

Group records by a category and calculate summaries for each group.

### Topics to prepare

- Why grouping is useful.
- Group rows using `groupby()`.
- Understand the split, apply, combine idea.
- Calculate group totals, averages, counts, minimums, or maximums.
- Group using one column and, if suitable, more than one column.
- Read and interpret grouped output.

### Example idea

Use student records with class names and marks. Group by class and calculate the average mark and number of students.

### Expected learner skill

Group a dataset by a meaningful category and explain what each summary represents.

### Caution

A grouped result may use the grouping column as its index. Show learners how to read that output.

---

## Session 35: Mini Project 4

**Status:** Project outline drafted from the title. Original project brief not inspected.

### Suggested project: Student Performance Analysis

Use a small student dataset to practise the data analysis concepts from Sessions 25-34.

Possible requirements:

1. Create or load a dataset containing student names, classes, and marks.
2. Inspect the data and calculate basic statistics.
3. Access and update selected Series and DataFrame values.
4. Add a calculated result column.
5. Identify and handle missing values.
6. Combine two small DataFrames if the project data is split.
7. Create a custom grade function.
8. Group students by class and calculate summary values.

### Completion criteria

The program should produce correct summaries, handle missing values deliberately, and explain the operations used.

### Caution

This is a suggested project, not the verified original Mini Project 4 brief.

---

## Session 36: Assessment 3

**Status:** Assessment outline drafted from the title. Original assessment brief not inspected.

### Suggested assessment coverage

- Mean, median, mode, and basic probability.
- Create and inspect a Series.
- Select and update DataFrame values.
- Add and remove rows or columns.
- Detect and handle missing values.
- Combine two DataFrames.
- Use built-in data functions.
- Write a small custom function.
- Group records and calculate summaries.

### Assessment design

Use a small, clearly described dataset. State the required input columns, expected output, and any assumptions. Include a mix of reading code, predicting output, and writing short solutions.

### Caution

Do not treat this suggested coverage as the original assessment rubric. The original slides and questions have not been inspected.
