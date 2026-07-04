def compute_polynomial(coefficients, x):
    result = 0
    n = len(coefficients)

    for i in range(n):
        result += coefficients[i] * (x ** (n - 1 - i))

    return result

coefficients = [1, -3, 2]
x_value = 5

result = compute_polynomial(coefficients, x_value)

print(f"The value of the polynomial at x = {x_value} is: {result}")