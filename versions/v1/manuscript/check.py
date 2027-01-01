"""Check bounded multiplier identities with exact rational interpolation."""

from fractions import Fraction


def recurrence(scale, maximum):
    values = [1, 0]
    for _ in range(2, maximum + 1):
        values.append(scale * values[-1] - scale**2 * values[-2])
    return values


def interpolate(points):
    nodes = list(points)
    differences = [Fraction(points[node]) for node in nodes]
    for order in range(1, len(nodes)):
        for index in range(len(nodes) - 1, order - 1, -1):
            differences[index] = (differences[index] - differences[index - 1]) / (
                nodes[index] - nodes[index - order]
            )
    coefficients = [differences[-1]]
    for node, offset in reversed(list(zip(nodes, differences))[:-1]):
        expanded = [Fraction(0)] * (len(coefficients) + 1)
        for degree, coefficient in enumerate(coefficients):
            expanded[degree] -= node * coefficient
            expanded[degree + 1] += coefficient
        expanded[0] += offset
        coefficients = expanded
    return coefficients


def evaluate(coefficients, point):
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * point + coefficient
    return value


def fitted_polynomial(values, multiplier, indices):
    points = {}
    for index in indices:
        source, target = values[index], values[multiplier * index]
        if source in points and points[source] != target:
            return None
        points[source] = target
    if len(points) < multiplier + 1:
        raise ValueError('Interpolation requires at least k+1 distinct inputs.')
    coefficients = interpolate(dict(list(points.items())[:multiplier + 1]))
    return coefficients if all(evaluate(coefficients, source) == target
                               for source, target in points.items()) else None


def main():
    maximum = 96
    accepted = rejected = 0
    for scale in range(-8, 9):
        if abs(scale) < 2:
            continue
        values = recurrence(scale, 24 * maximum)
        for multiplier in range(1, 25):
            even, odd = [fitted_polynomial(values, multiplier, range(parity, maximum + 1, 2))
                         for parity in (0, 1)]
            fits = (even is not None and odd is not None
                    and all(abs(left) == abs(right) for left, right in zip(even, odd)))
            if fits != (multiplier % 6 == 1):
                raise ValueError(f'Unexpected classification at t={scale}, k={multiplier}.')
            if fits:
                monomial = [0] * multiplier + [1]
                if even != monomial or odd != monomial:
                    raise ValueError(f'Unexpected polynomial at t={scale}, k={multiplier}.')
                accepted += 1
            else:
                rejected += 1
    print('Exact rational interpolation for 2 <= |t| <= 8, 1 <= k <= 24, 0 <= n <= 96:')
    print(f'{accepted} pairs fit X^k in both parities; {rejected} pairs admit no parity-sign identity on these indices.')


if __name__ == '__main__':
    main()
