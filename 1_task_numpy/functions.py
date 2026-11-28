def prod_non_zero_diag(x):
    res = 1
    for i in range(len(x)):
        if x[i][i]:
            res *= x[i][i]
    return res


def are_multisets_equal(x, y):
    return sorted(x) == sorted(y)


def max_after_zero(x):
    res = -1
    prev = -1
    for cur in x:
        if prev == 0:
            res = max(res, cur)
        prev = cur
    return res


def convert_image(img, coefs):
    h = len(img)
    w = len(img[0])
    d = len(img[0][0])

    res = []
    for i in range(h):
        row = []
        for j in range(w):
            sum = 0
            for k in range(d):
                sum += img[i][j][k] * coefs[k]
            row.append(sum)
        res.append(row)
    return res


def run_length_encoding(x):
    n = len(x)

    val = []
    cnt = []

    cur_val = x[0]
    cur_cnt = 0
    for cur in x:
        if x == cur_val:
            cur_cnt += 1
        else:
            val.append(cur_val)
            cnt.append(cur_cnt)
            cur_val = cur
            cur_cnt = 1
    val.append(cur_val)
    cnt.append(cur_cnt)

    return (val, cnt)


def pairwise_distance(x, y):
    n = len(x)
    m = len(y)
    d = len(x[0])

    res = []
    for i in range(n):
        row = []
        for j in range(m):
            sum = 0
            for k in range(d):
                sum += (x[i][j][k] - y[i][j][k]) ** 2
            row.append(sum ** 0.5)
        res.append(row)
    return res