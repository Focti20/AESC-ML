import numpy as np


def prod_non_zero_diag(x):
    diag = np.diagonal(x);
    return np.prod(diag[diag != 0])


def are_multisets_equal(x, y):
    return np.array_equal(np.sort(x), np.sort(y))


def max_after_zero(x):
    good = x[1:][x[:-1] == 0]
    return good.max() if len(good) else -1


def convert_image(img, coefs):
    return img @ coefs


def run_length_encoding(x):
    """Make run-length encoding.

    input:
    x -- 1-d numpy array
    output:
    elements, counters -- integer iterables

    Vectorized implementation.
    """

    pass


def pairwise_distance(x, y):
    """Return pairwise object distance.

    input:
    x, y -- 2d numpy arrays
    output:
    distance array -- 2d numpy array

    Vctorized implementation.
    """

    pass
