"""Exact integer signs for the example with n=20 and equal shifts 1000."""

from math import comb


def require(condition, claim):
    if not condition:
        raise ArithmeticError(claim)


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def scale(value, weight):
    return value[0] * weight, value[1] * weight


def multiply(left, right):
    return (left[0] * right[0] - left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


def product_coefficients(offsets):
    coefficients = [1]
    for offset in offsets:
        coefficients = [previous + offset * current for previous, current in
                        zip([0] + coefficients, coefficients + [0])]
    return coefficients


def horner(coefficients, point):
    value = (0, 0)
    for coefficient in reversed(coefficients):
        value = add(multiply(value, point), (coefficient, 0))
    return value


def product_value_and_slope(offsets, point):
    value, slope = (1, 0), (0, 0)
    for offset in offsets:
        factor = add(point, (offset, 0))
        value, slope = multiply(value, factor), add(multiply(slope, factor), value)
    return value, slope


def verify():
    degree_bound, center, shift = 20, 10, 1000
    point = (20, 750)
    coefficients = [0] * (degree_bound + 1)
    products_value, products_slope = (0, 0), (0, 0)
    for index in range(degree_bound + 1):
        other = degree_bound - index
        weight = comb(degree_bound, index) * shift ** (200 - 2 * (index - center)**2)
        first = [shift + part for part in range(index)] + [shift + part for part in range(other)]
        second = [2 * shift + part for part in range(index)] + list(range(other))
        for sign, offsets in ((1, first), (-1, second)):
            weighted = sign * weight
            for power, coefficient in enumerate(product_coefficients(offsets)):
                coefficients[power] += weighted * coefficient
            value, slope = product_value_and_slope(offsets, point)
            products_value = add(products_value, scale(value, weighted))
            products_slope = add(products_slope, scale(slope, weighted))
    require(coefficients[19:] == [0, 0], "Degree exceeds 18")
    require(all(coefficient > 0 for coefficient in coefficients[:19]), "A coefficient is nonpositive")
    value = horner(coefficients, point)
    slope = horner([power * coefficient for power, coefficient in enumerate(coefficients) if power], point)
    require((value, slope) == (products_value, products_slope), "Evaluation methods disagree")
    real_product = slope[0] * value[0] + slope[1] * value[1]
    require(real_product < 0, "The logarithmic-derivative test is not negative")
    print("n=20; alpha=beta=1000; x0=20+750i.")
    print("P has degree 18 and all 19 coefficients are positive.")
    print("Coefficient and factor expansions agree for P(x0) and P'(x0).")
    print("Re(P'(x0) * conjugate(P(x0))) < 0 in exact integer arithmetic.")


if __name__ == "__main__":
    verify()
