import math


def solve_quadratic(a, b, c):
    if a == 0:
        return None
    discriminant = b * b - 4 * a * c
    if discriminant < 0:
        return ()
    root = math.sqrt(discriminant)
    return ((-b + root) / (2 * a), (-b - root) / (2 * a))


def main():
    a = float(input('Enter a: '))
    b = float(input('Enter b: '))
    c = float(input('Enter c: '))
    roots = solve_quadratic(a, b, c)
    if roots is None:
        print('a must not be zero.')
    elif not roots:
        print('No real roots.')
    else:
        print(f'Roots: {roots[0]:g}, {roots[1]:g}')


if __name__ == '__main__':
    main()
