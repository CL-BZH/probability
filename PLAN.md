# Plan of the book and state of the work

This file lets the writing resume where it stopped. Update it with every
commit that changes the state of a chapter.

## Scope

The book continues *Measure Theory*, whose Chapters 13–17 (probability
spaces, independence, expectation and characteristic functions of real
variables, conditional expectation, discrete martingales, laws of large
numbers, central limit theorem) are cited and not repeated. It covers
the probability that machine learning uses beyond a first course, in
five parts (scope approved in December 2026):

1. **Gaussian structure** (Ch. 1–3): random vectors, Gaussian vectors,
   Gaussian processes.
2. **Concentration** (Ch. 4–7): sub-Gaussian and sub-exponential
   variables, martingale and Efron–Stein methods, high dimension,
   uniform bounds and generalisation.
3. **Information** (Ch. 8–9): entropy and divergences, maximum entropy
   and variational inference.
4. **Markov chains and Monte Carlo** (Ch. 10–13): Markov chains, mixing,
   Monte Carlo, MCMC.
5. **Continuous time** (Ch. 14–18): Brownian motion, the Itô integral,
   SDEs, filtering, diffusion models.

## Sources and their roles

- Part I: **Le Gall** Ch. 1 (Gaussian variables and processes),
  **Rasmussen–Williams**; companions Grimmett–Stirzaker, Garet–Kurtzmann,
  Ouvrard vol. 2, Särkkä–Solin Ch. 12.
- Part II: **Vershynin**; companions **Boucheron–Lugosi–Massart**,
  Shalev-Shwartz–Ben-David, Mohri et al.
- Part III: **Cover–Thomas**; companions Boucheron–Lugosi–Massart Ch. 4,
  Murphy (*Advanced Topics*).
- Part IV: **Levin–Peres**; companions Rubinstein–Kroese, Kroese–Chan,
  Gamerman–Lopes, Rosenthal.
- Part V: **Le Gall**; companions Särkkä–Solin, Särkkä–Svensson, Murphy
  Ch. 25 (diffusion models).
- General and French references for the calibration of the Essentials:
  Garet–Kurtzmann, Ouvrard 1–2, Grimmett–Stirzaker, Durrett.

Nothing is copied: statements, proofs, examples and exercises are our
own.

## Prerequisites in the series

- *Measure Theory*: Chapters 13–17 (and the integration theory before
  them).
- *Linear and Multilinear Algebra*: symmetric and positive operators,
  the spectral theorem, Cholesky, orthogonal projections (Chapters 9–10).
- *Advanced Calculus for Machine Learning*: change of variables
  (Chapter 20), differential calculus, ODEs and flows (Chapter 26),
  exponential families and the Fisher metric (Chapter 15).
- *Functional Analysis*: Hilbert spaces, reproducing kernels (for
  Chapter 3).
- *Differential Geometry*: information geometry (Chapter 17), cited in
  Chapter 9 only.

## Design decisions

- Random vectors are columns; covariance blocks `\Sigma_{XX}`,
  `\Sigma_{YX}`. Chapter 1 proves the uniqueness theorem for
  characteristic functions on R^n (Measure Theory proves it on R only)
  and the best affine predictor, whose Schur complement Chapter 2
  identifies with the Gaussian conditional covariance.
- Gaussian vectors (Chapter 2) are defined by their linear forms, so
  that degenerate ones are included; Exercise 1.14 already shows that
  for vectors m + LZ uncorrelated blocks are independent.
- Every chapter has a machine learning thread; the applied chapters
  (7, 9, 13, 17, 18) are about methods, the others about tools.

## State of the chapters

| Ch. | Title | Prefix | State |
|---|---|---|---|
| 1 | Random Vectors | `vectors` | drafted (14 exercises, 7 figures) |
| 2 | Gaussian Vectors | `gaussian` | drafted (11 exercises, 4 figures) |
| 3 | Gaussian Processes | `processes` | drafted (10 exercises, 4 figures) |
| 4 | Sub-Gaussian and Sub-Exponential Variables | `subgaussian` | drafted (11 exercises, 4 figures) |
| 5 | Martingale and Efron–Stein Methods | `differences` | drafted (8 exercises, 3 figures) |
| 6 | Concentration in High Dimension | `highdim` | drafted (7 exercises, 6 figures) |
| 7 | Uniform Bounds and Generalisation | `generalisation` | drafted (7 exercises, 3 figures) |
| 8 | Entropy and Divergence | `entropy` | drafted (8 exercises, 4 figures) |
| 9 | Maximum Entropy and Variational Inference | `variational` | drafted (8 exercises, 4 figures) |
| 10 | Markov Chains | `markov` | drafted (8 exercises, 3 figures) |
| 11 | Mixing Times | `mixing` | drafted (8 exercises, 3 figures) |
| 12 | Monte Carlo Methods | `montecarlo` | drafted (8 exercises, 5 figures) |
| 13 | Markov Chain Monte Carlo | `mcmc` | drafted (7 exercises, 3 figures) |
| 14 | Brownian Motion | `brownian` | drafted (7 exercises, 5 figures) |
| 15 | The Itô Integral | `ito` | drafted (8 exercises, 4 figures) |
| 16 | Stochastic Differential Equations | `sde` | drafted (8 exercises, 4 figures) |
| 17 | Filtering | `filtering` | drafted (7 exercises, 5 figures) |
| 18 | Diffusion Models | `diffusion` | drafted (6 exercises, 3 figures) |

"Drafted" means written, built and checked for consistency, not yet
reviewed. All eighteen chapters are drafted (December 2026); the
`chapterplan` boxes of the plan were replaced by the chapters as they
were written. A first review pass (six independent reviewers, three
chapters each, December 2026) checked the mathematics, the exercises
against their solutions, the citations against the books and the
captions against the data; its findings are fixed. The Essentials
volume (`book/essentials.tex`, `make essentials`, one file per chapter in
`book/essentials/`) is drafted and its stars calibrated against the
reference texts (`math-series/tools/terms/probability.py`, recorded in
`math-series/SOURCES.md`).

## Later

- Nothing pending; the Essentials are published in the `latest` release
  with the book and the solutions.
