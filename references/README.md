# References

The book is written from the textbooks below. Local copies, if any, go
in `references/pdf/`, which is not tracked by git. Nothing is copied
from them: statements, proofs, examples and exercises are written for
this book, and each chapter ends with a box giving the matching
sections.

## Main textbooks (cited in the sources boxes)

- J.-F. Le Gall, *Brownian Motion, Martingales, and Stochastic
  Calculus*, Springer, GTM 274, 2016.
- C. E. Rasmussen, C. K. I. Williams, *Gaussian Processes for Machine
  Learning*, MIT Press, 2006.
- R. Vershynin, *High-Dimensional Probability: An Introduction with
  Applications in Data Science*, Cambridge University Press, 2018 (the
  numbers cited also hold in the 2nd edition).
- S. Boucheron, G. Lugosi, P. Massart, *Concentration Inequalities: A
  Nonasymptotic Theory of Independence*, Oxford University Press, 2013.
- S. Shalev-Shwartz, S. Ben-David, *Understanding Machine Learning: From
  Theory to Algorithms*, Cambridge University Press, 2014.
- M. Mohri, A. Rostamizadeh, A. Talwalkar, *Foundations of Machine
  Learning*, 2nd edition, MIT Press, 2018.
- T. M. Cover, J. A. Thomas, *Elements of Information Theory*, 2nd
  edition, Wiley, 2006.
- D. A. Levin, Y. Peres, *Markov Chains and Mixing Times*, 2nd edition,
  American Mathematical Society, 2017.
- R. Y. Rubinstein, D. P. Kroese, *Simulation and the Monte Carlo
  Method*, 3rd edition, Wiley, 2017.
- S. Särkkä, A. Solin, *Applied Stochastic Differential Equations*,
  Cambridge University Press, 2019.
- S. Särkkä, L. Svensson, *Bayesian Filtering and Smoothing*, 2nd
  edition, Cambridge University Press, 2023.
- K. P. Murphy, *Probabilistic Machine Learning: Advanced Topics*, MIT
  Press, 2023.

## General references

- G. Grimmett, D. Stirzaker, *Probability and Random Processes*, 4th
  edition, Oxford University Press, 2020.
- O. Garet, A. Kurtzmann, *De l'intégration aux probabilités*, 2nd
  edition, Ellipses, 2019.
- J.-Y. Ouvrard, *Probabilités*, volumes 1 and 2, Cassini.
- J. K. Blitzstein, J. Hwang, *Introduction to Probability*, 2nd
  edition, CRC Press, 2019.
- R. Durrett, *Probability: Theory and Examples*, 5th edition, Cambridge
  University Press.
- O. Kallenberg, *Foundations of Modern Probability*, 3rd edition,
  Springer.
- J. S. Rosenthal, *A First Look at Rigorous Probability Theory*, World
  Scientific; *A First Look at Stochastic Processes*, World Scientific.
- R. Bhattacharya, E. C. Waymire, *A Basic Course in Probability
  Theory*, Springer.

## Further sources for single topics

- D. P. Kroese, J. C. C. Chan, *Statistical Modeling and Computation*,
  Springer (Monte Carlo, MCMC).
- D. Gamerman, H. F. Lopes, *Markov Chain Monte Carlo: Stochastic
  Simulation for Bayesian Inference*, CRC Press (MCMC).
- M. Mitzenmacher, E. Upfal, *Probability and Computing*, 2nd edition,
  Cambridge University Press (Chernoff bounds, the probabilistic
  method).
- A. Blum, J. Hopcroft, R. Kannan, *Foundations of Data Science*,
  Cambridge University Press (high dimension, random projections).
- A. Papoulis, S. U. Pillai, *Probability, Random Variables and
  Stochastic Processes*, McGraw-Hill (stationary processes).
- D. Simon, *Optimal State Estimation*, Wiley, and S. Thrun, W. Burgard,
  D. Fox, *Probabilistic Robotics*, MIT Press (filtering in practice).
- C. C. Aggarwal, *Probability and Statistics for Machine Learning*,
  Springer.

## Papers cited by name

Results quoted without proof and attributed in the text; they are not
used as sources for the exposition. Bibliographic data checked against
the publishers' records.

- R. C. Geary, The distribution of "Student's" ratio for non-normal
  samples, *Supplement to the Journal of the Royal Statistical Society*
  3(2) (1936), 178–184; E. Lukacs, A characterization of the normal
  distribution, *Annals of Mathematical Statistics* 13(1) (1942), 91–93
  (Chapter 2).
- M. F. Driscoll, The reproducing kernel Hilbert space structure of the
  sample paths of a Gaussian process, *Zeitschrift für
  Wahrscheinlichkeitstheorie und verwandte Gebiete* 26 (1973), 309–316
  (Chapter 3; the paper credits the fact used in the text to Parzen and
  proves the zero–one law it follows from).
- M. Kearns, L. Saul, Large deviation methods for approximate
  probabilistic inference, *Proceedings of UAI* (1998), 311–319; V. V.
  Buldygin, K. K. Moskvichova, The sub-Gaussian norm of a binary random
  variable, *Theory of Probability and Mathematical Statistics* 86
  (2013), 33–49 (Chapter 4).
- J. Baik, P. Deift, K. Johansson, On the distribution of the length of
  the longest increasing subsequence of random permutations, *Journal of
  the American Mathematical Society* 12(4) (1999), 1119–1178;
  O. Bousquet, A. Elisseeff, Stability and generalization, *Journal of
  Machine Learning Research* 2 (2002), 499–526 (Chapter 5).
- L. Tierney, Markov chains for exploring posterior distributions,
  *Annals of Statistics* 22(4) (1994), 1701–1728; G. O. Roberts,
  A. Gelman, W. R. Gilks, Weak convergence and optimal scaling of random
  walk Metropolis algorithms, *Annals of Applied Probability* 7(1)
  (1997), 110–120; G. O. Roberts, J. S. Rosenthal, Optimal scaling of
  discrete approximations to Langevin diffusions, *Journal of the Royal
  Statistical Society B* 60(1) (1998), 255–268 (Chapter 13).
- M. Hutzenthaler, A. Jentzen, P. E. Kloeden, Strong and weak divergence
  in finite time of Euler's method for stochastic differential equations
  with non-globally Lipschitz continuous coefficients, *Proceedings of
  the Royal Society A* 467 (2011), 1563–1576 (Chapter 16).
- P. Del Moral, *Feynman–Kac Formulae: Genealogical and Interacting
  Particle Systems with Applications*, Springer, Probability and Its
  Applications (2004) (Chapter 17).
- B. D. O. Anderson, Reverse-time diffusion equation models, *Stochastic
  Processes and their Applications* 12(3) (1982), 313–326;
  U. G. Haussmann, É. Pardoux, Time reversal of diffusions, *Annals of
  Probability* 14(4) (1986), 1188–1205; A. Hyvärinen, Estimation of
  non-normalized statistical models by score matching, *Journal of
  Machine Learning Research* 6 (2005), 695–709; P. Vincent, A connection
  between score matching and denoising autoencoders, *Neural
  Computation* 23(7) (2011), 1661–1674; J. Ho, A. Jain, P. Abbeel,
  Denoising diffusion probabilistic models, *Advances in Neural
  Information Processing Systems* 33 (2020); Y. Song,
  J. Sohl-Dickstein, D. P. Kingma, A. Kumar, S. Ermon, B. Poole,
  Score-based generative modeling through stochastic differential
  equations, *ICLR* (2021) (Chapter 18).
