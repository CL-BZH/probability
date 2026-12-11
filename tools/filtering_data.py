"""Data of the figures of Chapter 17 (Filtering and Smoothing).

Writes, in book/figures/:
  filtering-kalman.dat  a constant-velocity model in one dimension: the
                        exact discretisation (step 0.1) of
                        dX = (V, 0) dt + (0, sqrt(q)) dB with q = 0.5,
                        observed through the position with noise variance
                        r = 0.25, for 100 steps. Columns: time, true
                        position, observation, Kalman filter mean, RTS
                        smoother mean, error of the filter and two
                        filter standard deviations, error of the smoother
                        and two smoother standard deviations;
  filtering-sv.dat      a stochastic volatility model
                        X_k = 0.95 X_{k-1} + 0.3 W_k,
                        Y_k = exp(X_k / 2) V_k, for 200 steps, and a
                        bootstrap particle filter with N = 1000 particles,
                        resampling (multinomially) when the effective
                        sample size falls below N / 2. Columns: step,
                        true state, observation, filter mean, 5% and 95%
                        weighted quantiles, effective sample size before
                        resampling;
  filtering.tex         the root mean square errors of the observations,
                        the filter and the smoother in the first model,
                        and the number of resampling steps in the second.

Run from the repository root:  python3 tools/filtering_data.py
"""
import numpy as np

OUT = "book/figures/"
SCRIPT = "filtering_data.py"
rng = np.random.default_rng(2040)
macros = {}

# --- Kalman filter and RTS smoother -------------------------------------------
h, q, r, n = 0.1, 0.5, 0.25, 100
params = {"kfstep": h, "kfnoise": np.sqrt(r), "kfq": q}
A = np.array([[1.0, h], [0.0, 1.0]])
Q = q * np.array([[h ** 3 / 3, h ** 2 / 2], [h ** 2 / 2, h]])
H = np.array([[1.0, 0.0]])
L = np.linalg.cholesky(Q)
x = np.zeros((n + 1, 2))
x[0] = [0.0, 0.0]
for k in range(1, n + 1):
    x[k] = A @ x[k - 1] + L @ rng.standard_normal(2)
y = x[1:, 0] + np.sqrt(r) * rng.standard_normal(n)

m, P = np.array([0.0, 0.0]), np.diag([1.0, 1.0])
ms, Ps, mp, Pp = [m], [P], [None], [None]
for k in range(n):
    m_, P_ = A @ m, A @ P @ A.T + Q
    S = H @ P_ @ H.T + r
    K = P_ @ H.T / S
    m = m_ + (K * (y[k] - H @ m_)).ravel()
    P = P_ - K @ S @ K.T
    ms.append(m)
    Ps.append(P)
    mp.append(m_)
    Pp.append(P_)
sm, sP = [None] * (n + 1), [None] * (n + 1)
sm[n], sP[n] = ms[n], Ps[n]
for k in range(n - 1, -1, -1):
    G = Ps[k] @ A.T @ np.linalg.inv(Pp[k + 1])
    sm[k] = ms[k] + G @ (sm[k + 1] - mp[k + 1])
    sP[k] = Ps[k] + G @ (sP[k + 1] - Pp[k + 1]) @ G.T
lines = ["t x y mf ms ef bf es bs"]
for k in range(1, n + 1):
    sf, ss = np.sqrt(Ps[k][0, 0]), np.sqrt(sP[k][0, 0])
    lines.append("%.2f %.4f %.4f %.4f %.4f %.4f %.4f %.4f %.4f"
                 % (k * h, x[k, 0], y[k - 1], ms[k][0], sm[k][0],
                    ms[k][0] - x[k, 0], 2 * sf, sm[k][0] - x[k, 0],
                    2 * ss))
open(OUT + "filtering-kalman.dat", "w").write("\n".join(lines) + "\n")
macros["rmseobs"] = np.sqrt(np.mean((y - x[1:, 0]) ** 2))
macros["rmsefilt"] = np.sqrt(np.mean((np.array([ms[k][0] for k in
                                                range(1, n + 1)])
                                      - x[1:, 0]) ** 2))
macros["rmsesmooth"] = np.sqrt(np.mean((np.array([sm[k][0] for k in
                                                  range(1, n + 1)])
                                        - x[1:, 0]) ** 2))

# --- bootstrap particle filter for stochastic volatility ---------------------
phi, s, n, N = 0.95, 0.3, 200, 1000
params.update({"svN": N, "svphi": phi, "svs": s})
xs = np.zeros(n + 1)
xs[0] = rng.standard_normal() * s / np.sqrt(1 - phi ** 2)
for k in range(1, n + 1):
    xs[k] = phi * xs[k - 1] + s * rng.standard_normal()
ys = np.exp(xs[1:] / 2) * rng.standard_normal(n)


def wquantile(v, w, p):
    i = np.argsort(v)
    c = np.cumsum(w[i])
    return v[i][np.searchsorted(c, p)]


part = rng.standard_normal(N) * s / np.sqrt(1 - phi ** 2)
w = np.full(N, 1.0 / N)
rows, nres = [], 0
for k in range(1, n + 1):
    part = phi * part + s * rng.standard_normal(N)
    logg = -0.5 * ys[k - 1] ** 2 * np.exp(-part) - part / 2
    w = w * np.exp(logg - logg.max())
    w /= w.sum()
    ess = 1.0 / np.sum(w ** 2)
    rows.append((k, xs[k], ys[k - 1], np.sum(w * part),
                 wquantile(part, w, 0.05), wquantile(part, w, 0.95), ess))
    if ess < N / 2:
        idx = rng.choice(N, size=N, p=w)
        part, w = part[idx], np.full(N, 1.0 / N)
        nres += 1
lines = ["k x y m lo hi ess"] + ["%d %.4f %.4f %.4f %.4f %.4f %.1f" % r
                                 for r in rows]
open(OUT + "filtering-sv.dat", "w").write("\n".join(lines) + "\n")
macros["nresample"] = nres
macros["svcover"] = np.mean([(r[4] <= r[1] <= r[5]) for r in rows])

open(OUT + "filtering.tex", "w").write(
    "%% Generated by tools/%s -- do not edit by hand.\n" % SCRIPT
    + "".join("\\newcommand{\\%s}{%.4f}\n" % kv for kv in macros.items())
    + "".join("\\newcommand{\\%s}{%g}\n" % kv for kv in params.items()))
print(macros)
