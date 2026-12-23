# Style guide

Conventions shared by the book and its solutions volume. All environments
and macros are defined in `tex/style.tex`; the visual language is the one
of the companion books of the series. Documents use only the
environments listed here.

## Structure of a chapter of the book

```latex
\chapter{Title}
\label{ch:slug}
\chaptersubtitle{One-line subtitle}

\begin{chapterintro}
  One or two paragraphs of motivation, then "You will learn" + itemize.
  \prerequisites{...}
\end{chapterintro}

\section{...}   % motivation, definitions, results with proofs, examples

\begin{mlthread}[Title] where the mathematics shows up in ML \end{mlthread}
\begin{sources} matching sections of the textbooks \end{sources}
\begin{chaptersummary} itemize of the key results \end{chaptersummary}

\section*{Exercises}
\begin{exercise}[Title] \label{prefix:exr:name} ... \hint{...} \end{exercise}
```

Labels are prefixed with the chapter prefix: `prefix:sec:...`,
`prefix:def:...`, `prefix:thm:...`, `prefix:prop:...`, `prefix:ex:...`,
`prefix:fig:...`, `prefix:exr:...`. The prefixes are: `vectors`,
`gaussian`, `processes`, `subgaussian`, `differences`, `highdim`,
`generalisation`, `entropy`, `variational`, `markov`, `mixing`,
`montecarlo`, `mcmc`, `brownian`, `ito`, `sde`, `filtering`,
`diffusion`; the chapter labels are `ch:prefix`. Cross references in the
book use `\cref`.

Each exercise has a solution in `book/solutions/NN-slug.tex`, introduced
by `\solution{prefix:exr:name}`. The solutions volume reads the numbers
from `book/main.aux` (package `xr-hyper`, prefix `book-`): references to
the book are written `Theorem~\ref*{book-prefix:thm:name}`, not with
`\cref`.

## The textbooks

| Short name | Book |
|---|---|
| Le Gall | J.-F. Le Gall, *Brownian Motion, Martingales, and Stochastic Calculus*, Springer (GTM 274) |
| Rasmussen–Williams | C. E. Rasmussen, C. K. I. Williams, *Gaussian Processes for Machine Learning*, MIT Press |
| Vershynin | R. Vershynin, *High-Dimensional Probability*, Cambridge |
| Boucheron–Lugosi–Massart | S. Boucheron, G. Lugosi, P. Massart, *Concentration Inequalities*, Oxford |
| Shalev-Shwartz–Ben-David | S. Shalev-Shwartz, S. Ben-David, *Understanding Machine Learning*, Cambridge |
| Mohri et al. | M. Mohri, A. Rostamizadeh, A. Talwalkar, *Foundations of Machine Learning*, MIT Press |
| Cover–Thomas | T. M. Cover, J. A. Thomas, *Elements of Information Theory*, Wiley |
| Levin–Peres | D. A. Levin, Y. Peres, *Markov Chains and Mixing Times*, AMS |
| Rubinstein–Kroese | R. Y. Rubinstein, D. P. Kroese, *Simulation and the Monte Carlo Method*, Wiley |
| Särkkä–Solin | S. Särkkä, A. Solin, *Applied Stochastic Differential Equations*, Cambridge |
| Särkkä–Svensson | S. Särkkä, L. Svensson, *Bayesian Filtering and Smoothing*, 2nd edition, Cambridge |
| Murphy | K. P. Murphy, *Probabilistic Machine Learning: Advanced Topics*, MIT Press |
| Grimmett–Stirzaker | G. Grimmett, D. Stirzaker, *Probability and Random Processes*, Oxford |
| Garet–Kurtzmann | O. Garet, A. Kurtzmann, *De l'intégration aux probabilités*, Ellipses |
| Ouvrard | J.-Y. Ouvrard, *Probabilités*, volumes 1 and 2, Cassini |
| Blitzstein–Hwang | J. K. Blitzstein, J. Hwang, *Introduction to Probability*, CRC Press |

Further sources, used for single topics, are listed in
`references/README.md`.

## Cross-references to the other books of the series

Results of *Measure Theory* (`\measure{...}`), *Linear and Multilinear
Algebra* (`\linalg{...}`), *Advanced Calculus for Machine Learning*
(`\acml{...}`), *Functional Analysis* (`\funcan{...}`), *Differential
Geometry* (`\diffgeo{...}`), *Real Analysis* (`\realan{...}`) and
*Topology* (`\topo{...}`) are cited by number and not proved again; the
macros print the full title, in the book and in the solutions. Chapters
13--17
of *Measure Theory* (probability spaces, expectation, conditional
expectation, martingales, limit theorems) are the starting point of the
book and are not repeated.

## Environments

| Environment | Use |
|---|---|
| `theorem`, `proposition`, `lemma`, `corollary` | results that are proved, or quoted with an attribution |
| `definition` | definitions |
| `example` | worked examples |
| `example*` | unnumbered worked examples and counterexamples, with a title and a `\pagelabel`; used so that an example added later does not renumber the results that follow |
| `remark` | side comments |
| `intuition` | what a definition or result says, in words |
| `pitfall` | common mistakes |
| `mlthread` | where the mathematics shows up in machine learning |
| `keyidea` | an idea that organises a whole section |
| `sources` | matching sections of the textbooks |
| `chapterintro`, `chaptersummary`, `chapterplan` | chapter frame |
| `exercise` (+ `\hint`) | exercises of the book, numbered per chapter |

## Unnumbered items and citations

An unnumbered item that is cited elsewhere (a `pitfall`, an `intuition`
box, an `example*`, a run-in paragraph) gets a title and
`\pagelabel{prefix:kind:name}` (kinds: `pit`, `ex`, `par`, `rem`), and
is cited by its title and page, never by its position:

```latex
\begin{pitfall}[Measurability]
\pagelabel{generalisation:pit:measurability}
...
the pitfall ``Measurability'' (p.~\pageref{generalisation:pit:measurability})
```

In the solutions and in the Essentials the same label is read through
`xr`: `(p.~\pageref*{book-generalisation:pit:measurability} of the book)`.
Worked examples with numbers are `example` or `example*` boxes, not
`intuition` boxes or run-in paragraphs.

An Essentials box that summarises a section of the book carries the
label of the section (`prefix:sec:name`); its corner then reads
"Section 7.1, p. 86" (`\bkp` in `tex/essentials.tex`, the series
template, does this), and in the text a section is cited as
`Section~\bk{prefix:sec:name}`, a figure as `Figure~\bk{prefix:fig:name}`.
Where a box would be cut by a page break although it fits on a page,
`\bookroom{<n>\baselineskip}` before the box (or before the heading above
it) moves it whole to the next page.

## Placement of figures

A figure sits on the page of the text that introduces it, and every
figure is cited in the text (`\cref`). Most figures are floats
(`[ht]`, `[!t]`), placed in the source next to the citing paragraph.
When a float cannot be made to land on the right page, the shared tools
are `[H]` (package `float`: the figure exactly where the source has it)
and `\bookroom{<length>}` before the statement or paragraph that must
stay with its figure (a new page unless that much room is left; it is
the hard `\Needspace` of the package `needspace`). No chapter-local
layout macros, no raw `\vskip`/`\penalty`, and not the soft
`\needspace`, which under `\raggedbottom` can break a page that still
has room. In a figure with two panels, the left panel is pushed to the
left margin and the right one to the right margin
(`\noindent ... \hfill ...`).

## Notation and conventions

- `(\Omega,\mathcal F,\Prob)` is the underlying probability space;
  `\E`, `\Var`, `\Cov`, `\Corr`; `\Prob_X` is the law of `X`;
  `\eqd` is equality in law, `\indep` independence, `\ind_A` an
  indicator, `\Normal(m,\Sigma)` a normal law, `\Borel(\R^n)` the
  Borel sets.
- Vectors are columns, `u\tp v` the dot product, `\norm u` the
  Euclidean norm; `A\psd0` means symmetric positive semidefinite.
- `\Cov(X)` is a covariance matrix, `\Cov(X,Y)=\E[(X-\E X)(Y-\E Y)\tp]`
  a cross-covariance; blocks are written `\Sigma_{XX}`, `\Sigma_{YX}`.
- Conditional densities are written `r(x\cond y)`; `\KL{P}{Q}` is the
  Kullback--Leibler divergence and `\TV{P-Q}` the total variation norm.
- Characteristic functions are `\varphi_X(u)=\E[e^{iu\tp X}]`.

## Proofs and figures

- Proofs are written step by step. A proof longer than a few lines is
  cut into labelled steps (`\emph{Step 1: title.}`), each saying what it
  proves before proving it. Most proofs start by saying why the result
  should be true and how the argument goes.
- A figure accompanies every definition or result that has a picture.
  Figures are drawn with TikZ or pgfplots in the source, and are
  labelled `prefix:fig:...`.
- Data of figures that are read quantitatively are computed by a script
  `tools/<name>_data.py` (NumPy only, seeded random generators), which
  writes `book/figures/*.dat` and `book/figures/*.tex` (macros for the
  numbers quoted in captions). Numbers in captions come from these
  macros, never typed by hand. The continuous integration reruns every
  script and checks that the committed files are unchanged. File names
  in `book/figures` must stay distinct when case is ignored.

## Writing

- Explain before formalising: motivation, then definition, then result
  and proof, then an example.
- A definition only defines. When a definition relies on a fact, the
  fact gets its own statement and proof.
- Every result that is stated is proved; a result that is only quoted is
  attributed.
- Nothing is copied from the textbooks: statements, proofs and exercises
  are written in our own words, and a textbook is cited where it is
  followed.
- LaTeX sources are wrapped at 80 columns.
