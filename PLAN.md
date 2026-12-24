# Plan of the book

## Scope

The book continues *Measure Theory*, whose Chapters 13–17 (probability
spaces, independence, expectation and characteristic functions of real
variables, conditional expectation, discrete martingales, laws of large
numbers, central limit theorem) are cited and not repeated. It covers
the probability that machine learning uses beyond a first course, in
five parts:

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
- General references: Garet–Kurtzmann, Ouvrard 1–2, Grimmett–Stirzaker, Durrett.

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
