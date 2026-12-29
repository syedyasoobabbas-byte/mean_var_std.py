# Mean-Variance-Standard Deviation Calculator

A Python function that uses NumPy to calculate statistics for a 3×3 matrix.
Built as a freeCodeCamp *Data Analysis with Python* project.

## What it calculates
Mean, variance, standard deviation, max, min and sum, each:
- down the columns
- across the rows
- over all nine values

## Requirements
- Python 3
- NumPy (`pip install numpy`)

## Usage
```python
from mean_var_std import calculate

result = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
print(result["mean"])
# [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0]
```

The function raises a `ValueError` if the list doesn't contain nine numbers.
