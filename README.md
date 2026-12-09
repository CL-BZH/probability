# Probability for Machine Learning

A course in the probability that machine learning uses beyond a first
course: Gaussian vectors and processes, concentration inequalities and
generalisation bounds, entropy and variational inference, Markov chains
and Monte Carlo methods, and stochastic calculus up to filtering and
diffusion models. It starts where the probability chapters of
[*Measure Theory*](https://github.com/CL-BZH/measure-theory) stop.

The book follows several textbooks, listed below; each chapter ends with
a box giving the matching sections. Nothing is copied from them: the
statements, proofs, examples and exercises are written for this book.

- **The book** (`book/`) explains each topic once, with step-by-step
  proofs and a figure wherever a picture helps. Each chapter ends with
  exercises; the solutions are in a separate volume.
- **The Essentials** (`book/essentials.tex`), a revision volume: for each
  chapter of the book, the definitions, statements, methods, proofs worth
  knowing, classic examples, pitfalls and typical exercises, ranked by
  stars (0 to 3), without the full proofs. Every box can be read on its
  own; its corner gives the number and page of the result in the book.

**Prerequisites.** Chapters 13–17 of [*Measure
Theory*](https://github.com/CL-BZH/measure-theory) (probability spaces,
expectation, conditional expectation, martingales, limit theorems),
[*Linear and Multilinear
Algebra*](https://github.com/CL-BZH/linear-algebra) (symmetric matrices
and the spectral theorem), [*Advanced Calculus for Machine
Learning*](https://github.com/CL-BZH/advanced-calculus-for-ml) (change of
variables, differential equations) and [*Functional
Analysis*](https://github.com/CL-BZH/functional-analysis) (Hilbert
spaces). Results of other books are cited by number and not proved
again.

**Status: drafted.** All eighteen chapters are written, with exercises,
solutions and figures, and have had a first review by six independent
reviewers; the Essentials are drafted. `PLAN.md` records the plan
of the book and the state of the work.

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/probability/releases/download/latest/Probability_for_Machine_Learning.pdf)
- [solutions to the exercises](https://github.com/CL-BZH/probability/releases/download/latest/Probability_for_Machine_Learning_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/probability/releases/download/latest/Probability_for_Machine_Learning_Essentials.pdf) (revision volume)

## Contents and main sources

| | Chapter | Status | Main sources |
|---|---|---|---|
| | **I. Gaussian Structure** | | |
| 1 | Random Vectors | drafted | Grimmett–Stirzaker 2.5, 4.5–4.8, 5.7–5.9; Garet–Kurtzmann 5–6, 9 |
| 2 | Gaussian Vectors | drafted | Le Gall 1, Garet–Kurtzmann 12, Ouvrard 13 |
| 3 | Gaussian Processes | drafted | Rasmussen–Williams 2, 4–5; Le Gall 1 |
| | **II. Concentration** | | |
| 4 | Sub-Gaussian and Sub-Exponential Variables | drafted | Vershynin 2, Boucheron–Lugosi–Massart 2 |
| 5 | Martingale and Efron–Stein Methods | drafted | Boucheron–Lugosi–Massart 3, 6 |
| 6 | Concentration in High Dimension | drafted | Vershynin 3–5 |
| 7 | Uniform Bounds and Generalisation | drafted | Shalev-Shwartz–Ben-David 4–6, 26; Mohri et al. 3 |
| | **III. Information** | | |
| 8 | Entropy and Divergence | drafted | Cover–Thomas 2, 8, 11 |
| 9 | Maximum Entropy and Variational Inference | drafted | Cover–Thomas 12, Murphy (*Advanced Topics*) 10 |
| | **IV. Markov Chains and Monte Carlo** | | |
| 10 | Markov Chains | drafted | Levin–Peres 1–2, Grimmett–Stirzaker 6 |
| 11 | Mixing Times | drafted | Levin–Peres 4–5, 12–13 |
| 12 | Monte Carlo Methods | drafted | Rubinstein–Kroese 2, 5; Kroese–Chan 7 |
| 13 | Markov Chain Monte Carlo | drafted | Rubinstein–Kroese 6, Gamerman–Lopes 5–6 |
| | **V. Continuous Time** | | |
| 14 | Brownian Motion | drafted | Le Gall 2–3 |
| 15 | The Itô Integral | drafted | Le Gall 4–5, Särkkä–Solin 4 |
| 16 | Stochastic Differential Equations | drafted | Le Gall 8, Särkkä–Solin 4–8 |
| 17 | Filtering | drafted | Särkkä–Svensson 6–8, 11–12, Murphy (*Advanced Topics*) 8, 13, 29 |
| 18 | Diffusion Models | drafted | Murphy (*Advanced Topics*) 25, Särkkä–Solin |

The textbooks are listed with full references in `STYLE.md`; the
further sources used for single topics are in `references/README.md`.

## Building

```sh
cd book
make             # the book: main.pdf
make solutions   # the solutions volume (builds the book first)
make chapter CH=chapters/01-random-vectors   # a single chapter
```

The figure data are produced by `python3 tools/<name>_data.py` (NumPy),
run from the repository root.

## License

MIT, see `LICENSE`.
