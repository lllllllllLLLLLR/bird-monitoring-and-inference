"""Independent probability examples replacing a broken download, without a grader."""
import numpy as np
from scipy import stats


def probabilities():
    poisson = stats.poisson(3)
    return {
        "P(X = 1)": poisson.pmf(1),
        "P(X <= 1)": poisson.cdf(1),
        "P(X >= 2)": poisson.sf(1),
        "normal 95th percentile": stats.norm.ppf(0.95),
        "P(Exp(1) < 2)": stats.expon.cdf(2),
    }


def density_exp(x):
    return np.exp(-np.where(np.asarray(x) >= 0, x, np.inf))


if __name__ == "__main__":
    values = probabilities()
    np.testing.assert_allclose(values["P(X <= 1)"] + values["P(X >= 2)"], 1)
    np.testing.assert_allclose(values["P(X = 1)"], 3 * np.exp(-3))
    np.testing.assert_allclose(stats.norm.cdf(values["normal 95th percentile"]), 0.95)
    grid = np.linspace(-2, 10, 201)
    np.testing.assert_allclose(density_exp(grid), stats.expon.pdf(grid))
    for label, value in values.items():
        print(f"{label}: {value:.5f}")
