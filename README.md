# Day-45-Compute-Polynomial

Day 45/100 - Python Program to Compute a Polynomial Equation

# Compute a Polynomial Equation

A program to evaluate a mathematical polynomial equation for a specific given value of $x$ using a list of its coefficients.

## 📝 Description

This program calculates the final numerical value of a polynomial equation. It utilizes a dedicated function `compute_polynomial(coefficients, x)` that accepts a list of numbers representing the polynomial's coefficients (ordered from the highest degree term down to the constant) and the target value for $x$.

The calculation is handled using a standard iterative approach. It determines the highest power based on the length of the coefficient list (`n = len(coefficients)`). A `for` loop then iterates through the list, multiplying each coefficient by $x$ raised to its corresponding descending power (`n - 1 - i`), and adds it to a running `result` total. The driver code currently tests this logic with hardcoded values to demonstrate its functionality.

---

## 🎯 Problem Statement

### Input:

* **Input 1:** A Python list containing numerical `coefficients` (currently hardcoded as `[1, -3, 2]`).


* **Input 2:** A numerical value for `x` (currently hardcoded as `5`).



### Output:

* A formatted string stating: "The value of the polynomial at x = [x_value] is: [result]".



### Rules:

1. The program must define a function to process the polynomial calculation.


2. Initialize a starting result variable to `0`.


3. Determine the number of terms using `len(coefficients)`.


4. Iterate over the coefficients using a `for` loop.


5. In each iteration, compute `coefficients[i] * (x  (n - 1 - i))` and add it to the running result.


6. Return and print the final computed value.



---

## 💡 Examples

### Example 1 (Standard Execution)

**Input (Hardcoded):**

```python
coefficients = [1, -3, 2]
x_value = 5

```

**Output:**

```text
The value of the polynomial at x = 5 is: 12

```

**Explanation:** The list `[1, -3, 2]` represents the polynomial $1x^2 - 3x + 2$. Substituting $x = 5$ evaluates to $1(5^2) - 3(5) + 2$. This simplifies to $25 - 15 + 2 = 12$.

### Example 2 (Hypothetical Modification: Higher Degree)

**Input (Modified):**

```python
coefficients = [2, 0, 1]
x_value = 3

```

**Output:**

```text
The value of the polynomial at x = 3 is: 19

```

**Explanation:** The list `[2, 0, 1]` represents $2x^2 + 0x + 1$. Note that the `0` acts as a placeholder for the $x^1$ term. Substituting $x = 3$ evaluates to $2(3^2) + 0(3) + 1$, which is $18 + 0 + 1 = 19$.

### Example 3 (Hypothetical Modification: Constant Polynomial)

**Input (Modified):**

```python
coefficients = [7]
x_value = 10

```

**Output:**

```text
The value of the polynomial at x = 10 is: 7

```

**Explanation:** The list `[7]` represents a constant polynomial $7x^0$. Regardless of the $x$ value, the loop executes once (`i = 0`, `n = 1`), calculating $7 \times (10^0) = 7$.

---

## 🚀 How to Use

1. **Clone this repository** (or save the script as "Day 45.py").

```bash
git clone https://github.com/adiaryaz/Day-45-Compute-Polynomial.git
cd compute-polynomial

```

2. **Run the program**:

```bash
python "Day 45.py"

```

To test different equations, simply open "Day 45.py" in a text editor and modify the `coefficients` list and `x_value` variables inside the code before running it.
