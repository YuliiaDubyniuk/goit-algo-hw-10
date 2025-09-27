import random
import matplotlib.pyplot as plt
import numpy as np
import scipy.integrate as spi
from tabulate import tabulate


def f(x):
    return np.exp(-x**2)


a = 0
b = 2


def monte_carlo_integral(f, a, b, experiments_num=5, points_num=1000):
    """
    Monte Carlo estimate of the integral of f(x) from a to b.
    Return average area of the figure under the curve over experiments.
    """
    average_integral = 0
    all_points = []
    under_curve_points = []

    # estimate y_max using sampling
    y_max = max(f(a + (b - a) * i / 1000) for i in range(1001))

    for _ in range(experiments_num):
        # generate random points
        points = [(random.uniform(a, b), random.uniform(0, y_max))
                  for _ in range(points_num)]
        all_points.extend(points)

        # select points under the curve
        inside_points = [point for point in points if point[1] <= f(point[0])]
        under_curve_points.extend(inside_points)

        # area estimate
        M = len(inside_points)
        N = len(points)
        area = (M / N) * (b - a) * y_max
        average_integral += area

    # average over experiments
    average_integral /= experiments_num
    return average_integral, all_points, under_curve_points


if __name__ == "__main__":
    num_experiments = 5
    points_per_experiment = 100

    # Monte Carlo simulation
    est_result, all_points, under_curve_points = monte_carlo_integral(
        f, a, b, num_experiments, points_per_experiment
    )

    # extract x and y coordinates for plotting
    x_all, y_all = zip(*all_points)
    x_under, y_under = zip(
        *under_curve_points) if under_curve_points else ([], [])

    # creating a range of values ​for x
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    # creating a plot
    fig, ax = plt.subplots()
    ax.plot(x, y, 'r', linewidth=2)

    # filling ares under the curve
    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    # plot points
    ax.scatter(x_all, y_all, s=10, color='blue', alpha=0.8, label='All points')
    ax.scatter(x_under, y_under, s=10, color='green',
               alpha=0.5, label='Points under curve')

    # plot set up
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')
    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title('Plot of the integral of f(x) = exp(-x^2) from ' +
                 str(a) + ' до ' + str(b))
    plt.grid()
    plt.show()

    # calculate exact result of the integral
    exact_result, quad_error = spi.quad(f, a, b)

    num_points = [100, 1000, 10000, 100000]

    results = []
    for num in num_points:
        est_result, x_rand, fx = monte_carlo_integral(
            f, a, b, points_num=num)
        error = abs(exact_result - est_result)
        results.append([num, f"{est_result:.6f}", f"{error:.6f}"])

    # include exact result as a separate row
    results.append(
        ["Exact (quad)", f"{exact_result:.6f}", f"{quad_error:.15f}"])

    # Print results table
    print(tabulate(results, headers=[
          "N / Method", "Estimate", "Error"], tablefmt="grid"))
