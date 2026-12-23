"""Data of the figures of Chapter 16 (Stochastic Differential Equations).

Writes, in book/figures/:
  sde-orders.dat    for geometric Brownian motion dS = mu S dt + sigma S dB
                    (mu = 1.5, sigma = 1, S_0 = 1, T = 1) and the
                    Euler-Maruyama scheme with steps h = 2^-k,
                    k = 2, ..., 9: the strong error E|S_T - S^h_T|
                    (20000 paths, exact solution from the same Brownian
                    increments) and the weak error |E S_T - E S^h_T|,
                    computed exactly as e^{mu T} - (1 + mu h)^{T/h};
  sde-trace.dat     a path of the Langevin diffusion dX = -U'(X) dt +
                    sqrt(2) dB for the double well U(x) = (x^2 - 1)^2 on
                    [0, 100], from the Euler-Maruyama scheme with h = 0.01
                    (every 10th point written);
  sde-hist.dat      histograms (as densities) of 200 independent chains of
                    the unadjusted Langevin algorithm with h = 0.01 and
                    h = 0.05, run for 100 time units after a burn-in of 10;
  sde-target.dat    the density e^{-U} / Z;
  sde-picard.dat    for dX = -2 X dt + dB, X_0 = 1.5, on [0, 1] and one
                    Brownian path (2^10 steps, its own random generator):
                    the Picard iterates X^0, X^1, X^2, X^3, X^6 (time
                    integrals as left Riemann sums on the grid) and their
                    limit, obtained by iterating 60 times;
  sde.tex           the fitted slopes of the two errors (log-log
                    regression in h), and the uniform distances of the
                    Picard iterates 1, 2, 3 and 6 to their limit.

Run from the repository root:  python3 tools/sde_data.py
"""
import numpy as np

OUT = "book/figures/"
SCRIPT = "sde_data.py"
rng = np.random.default_rng(2039)
macros = {}

# --- strong and weak orders for geometric Brownian motion -------------------
mu, sigma, T, M, K = 1.5, 1.0, 1.0, 20000, 2 ** 10
dW = rng.standard_normal((M, K)) * np.sqrt(T / K)
exact = np.exp((mu - sigma ** 2 / 2) * T + sigma * dW.sum(axis=1))
rows = []
for k in range(2, 10):
    n = 2 ** k
    h = T / n
    dB = dW.reshape(M, n, K // n).sum(axis=2)
    S = np.ones(M)
    for j in range(n):
        S = S + mu * S * h + sigma * S * dB[:, j]
    strong = np.mean(np.abs(exact - S))
    weak = np.exp(mu * T) - (1 + mu * h) ** n
    rows.append((h, strong, weak))
lines = ["h strong weak"] + ["%.6f %.6f %.6f" % r for r in rows]
open(OUT + "sde-orders.dat", "w").write("\n".join(lines) + "\n")
lh = np.log([r[0] for r in rows])
macros["strongslope"] = np.polyfit(lh, np.log([r[1] for r in rows]), 1)[0]
macros["weakslope"] = np.polyfit(lh, np.log([r[2] for r in rows]), 1)[0]


# --- Langevin diffusion in a double well -------------------------------------
def grad(x):
    return 4 * x * (x * x - 1)


h = 0.01
x, trace = -1.0, [-1.0]
xi = rng.standard_normal(10000)
for j in range(10000):
    x = x - grad(x) * h + np.sqrt(2 * h) * xi[j]
    trace.append(x)
lines = ["t x"] + ["%.2f %.4f" % (j * h, trace[j])
                   for j in range(0, 10001, 10)]
open(OUT + "sde-trace.dat", "w").write("\n".join(lines) + "\n")

edges = np.linspace(-2.0, 2.0, 81)
dens = []
CHAINS, BURN, RUN = 200, 10, 100
for h in (0.01, 0.05):
    X = np.zeros(CHAINS)
    burn, n = int(BURN / h), int(RUN / h)
    samples = []
    for j in range(burn + n):
        X = X - grad(X) * h + np.sqrt(2 * h) * rng.standard_normal(CHAINS)
        if j >= burn:
            samples.append(X.copy())
    dens.append(np.histogram(np.concatenate(samples), bins=edges,
                             density=True)[0])
lines = ["left d0 d1"]
for j in range(len(edges) - 1):
    lines.append("%.3f %.4f %.4f" % (edges[j], dens[0][j], dens[1][j]))
lines.append("%.3f 0 0" % edges[-1])
open(OUT + "sde-hist.dat", "w").write("\n".join(lines) + "\n")

y = np.linspace(-2.0, 2.0, 401)
fine = np.linspace(-4.0, 4.0, 80001)
Z = np.sum(np.exp(-(fine ** 2 - 1) ** 2)) * (fine[1] - fine[0])
lines = ["x p"] + ["%.3f %.5f" % (v, np.exp(-(v * v - 1) ** 2) / Z)
                   for v in y]
open(OUT + "sde-target.dat", "w").write("\n".join(lines) + "\n")

# --- Picard iterates ----------------------------------------------------------
rng2 = np.random.default_rng(2052)
n2 = 2 ** 10
hp = 1.0 / n2
tp = np.linspace(0.0, 1.0, n2 + 1)
Bp = np.concatenate([[0.0], np.cumsum(rng2.standard_normal(n2))]) \
    * np.sqrt(hp)
x0p = 1.5


def picard(X):
    integral = np.concatenate([[0.0], np.cumsum(X[:-1]) * hp])
    return x0p - 2.0 * integral + Bp


its = [np.full(n2 + 1, x0p)]
for k in range(60):
    its.append(picard(its[-1]))
lim = its[-1]
lines = ["t x0 x1 x2 x3 x6 lim"]
for i in range(0, n2 + 1, 2):
    lines.append("%.5f %.5f %.5f %.5f %.5f %.5f %.5f"
                 % (tp[i], its[0][i], its[1][i], its[2][i], its[3][i],
                    its[6][i], lim[i]))
open(OUT + "sde-picard.dat", "w").write("\n".join(lines) + "\n")
for k, name in ((1, "picardone"), (2, "picardtwo"), (3, "picardthree"),
                (6, "picardsix")):
    macros[name] = np.max(np.abs(its[k] - lim))

open(OUT + "sde.tex", "w").write(
    "%% Generated by tools/%s -- do not edit by hand.\n" % SCRIPT
    + "".join("\\newcommand{\\%s}{%.4f}\n" % kv for kv in macros.items())
    + "".join("\\newcommand{\\%s}{%d}\n" % kv for kv in
              (("sdepaths", M), ("sdechains", CHAINS), ("sdeburn", BURN),
               ("sdeend", BURN + RUN))))
print(macros, rows)
