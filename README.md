<h1 align="center">Genetic algorithms on N-queens and Rastrigin</h1>

<p align="center">
  One genetic algorithm, two classic problems: placing eight queens that do not attack each other,<br>
  and minimizing a function with 26 billion local minima in 10,000 evaluations.
</p>

<p align="center">
  <a href="https://github.com/hugoassisj/genetic-algorithm-queens-rastrigin/actions/workflows/tests.yml"><img src="https://github.com/hugoassisj/genetic-algorithm-queens-rastrigin/actions/workflows/tests.yml/badge.svg" alt="tests"></a>
  <img src="https://img.shields.io/badge/python-3.12%2B-3776ab?logo=python&logoColor=white" alt="Python 3.12 or later">
  <a href="genetic_algorithm.ipynb"><img src="https://img.shields.io/badge/notebook-Jupyter-f37626?logo=jupyter&logoColor=white" alt="Jupyter notebook"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2ea44f" alt="MIT license"></a>
  <a href="https://github.com/astral-sh/ruff"><img src="https://img.shields.io/badge/lint-ruff-d7ff64?logo=ruff&logoColor=black" alt="linted with Ruff"></a>
</p>

<p align="center">
  <a href="#results">Results</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#the-assignment">The assignment</a> ·
  <a href="genetic_algorithm.ipynb">Notebook</a>
</p>

Everything lives in a single notebook, [`genetic_algorithm.ipynb`](genetic_algorithm.ipynb): the algorithm, the
experiments, the charts and their interpretation. Settings are tuned on separate runs, every result covers 100
to 1,000 independent runs, and each comparison comes with a confidence interval or a corrected hypothesis test.

## Results

| | 8 queens | Rastrigin, 10 variables |
|---|---|---|
| **Genetic algorithm** | solved in 1,000 of 1,000 runs, in **44 generations** on average (95 % CI 41 to 48) | median cost **0.026** (95 % CI 0.014 to 0.050); 78 of 100 runs find the global basin |
| **Without crossover** | 48 generations, no significant difference | median cost 1.6 |
| **Random search** | 1.9 times more evaluations | median cost 71 |

### N-queens

<p align="center">
  <img src="docs/figures/queens-solution.png" width="80%" alt="Left, a random board with two pairs of queens attacking each other. Right, a solution found by the genetic algorithm.">
</p>

Eight queens are easy: one permutation in 438 is a solution, so even random search gets there. The advantage of
evolution appears on larger boards. With 16 queens the genetic algorithm needs about 20,000 evaluations, 71 times
fewer than random search. Crossover does not help on this problem, and from 12 queens on it slows the search slightly.

<p align="center">
  <img src="docs/figures/queens-scaling.png" width="80%" alt="Mean evaluations to a solution for 8 to 16 queens on a log scale. Random search grows from 438 to 1.4 million, the genetic algorithm from about 250 to 20,000, and mutation only stays slightly below it.">
</p>

### Rastrigin function

<p align="center">
  <img src="docs/figures/rastrigin-landscape.png" width="80%" alt="The Rastrigin function of one variable, a parabola with a local minimum near every integer, and of two variables, a bowl covered with regular peaks and pits.">
</p>

The form of the mutation decides the outcome. Flipping bits independently leaves the search trapped at a median cost of 8.1.
Flipping them in bursts inside one variable lets it jump to any basin, and the median drops to 0.026. Crossover is
valuable here, because each variable contributes to the cost on its own.

<p align="center">
  <img src="docs/figures/rastrigin-distribution.png" width="80%" alt="Final cost of 100 runs per algorithm on a log scale. The genetic algorithm has a median of 0.026, mutation only 1.6, independent flips 8.1 and random search 71.">
</p>

Most runs that miss the global minimum stop just above 0.995, the cost of leaving a single variable in a neighboring basin.

## How it works

Both problems share the same loop. Only the representation and the operators change.

| | N-queens | Rastrigin |
|---|---|---|
| Representation | permutation: the row of the queen in each column | 16 bits per variable |
| Cost | pairs of queens on a common diagonal | the function itself |
| Parent selection | tournament | tournament or roulette wheel, 50 % each |
| Crossover | cut-and-crossfill, always a valid permutation | one cut point per variable |
| Mutation | swap two queens | bit flips, in bursts within a variable |
| Replacement | the best individual survives, children replace the rest | same |

## Quick start

With [uv](https://docs.astral.sh/uv/), which creates the virtual environment and installs the locked dependencies:

```bash
git clone https://github.com/hugoassisj/genetic-algorithm-queens-rastrigin.git
cd genetic-algorithm-queens-rastrigin
uv sync
uv run jupyter lab genetic_algorithm.ipynb
```

Run all the cells to reproduce every number above; it takes about two minutes on a ten-core laptop. The charts are
interactive in Jupyter: hover for values, zoom, and rotate the 3D surface. GitHub shows static copies.

`uv run python scripts/build.py` reruns the notebook in place and refreshes the figures of this page. It needs Google
Chrome to export the images.

## The assignment

This is the first computer assignment of EEE882 Evolutionary Computation, a master's course taught by Prof. Frederico
Gadelha Guimarães. Its original statement follows, with light formatting and language edits.

<details open>
<summary><b>Assignment 1: the N-queens problem</b></summary>

Given a regular chessboard (*N*×*N* dimensions) and *N* queens, the *N*-queens problem is to place them on the board so
that no queen may capture another queen. Figure 1 illustrates the capture area of a queen positioned on the board:
horizontally, vertically or diagonally.

<p align="center">
  <img src="docs/assignment/capture-area.jpg" alt="Chessboard with the squares a queen can capture"><br>
  <sub>Figure 1: area where one queen can capture another queen on an 8×8 board.</sub>
</p>

The problem can be formulated as a classical constraint satisfaction problem, whose goal is to find a configuration
of the queens on the board that does not violate any constraint. To solve it with a genetic algorithm (GA) we must first
define:

- a representation (codification) for the individuals, i.e. candidate solutions;
- a fitness function to evaluate the performance of a candidate solution;
- one or more genetic variation operators;
- one or more selection mechanisms;
- a stop criterion, for example the number of generations or a fitness value.

Some suggestions to be used in the implementation are:

- **Representation**
  - Phenotype (*f*): a configuration of a chessboard with *N* queens.
  - Genotype (*g*) or chromosome: a permutation of the integers 1, 2, 3, …, *N*. That is,
    *g* = {*i*₁, *i*₂, …, *i*ₙ} denotes a configuration where the *k*-th column (vector position) contains a queen in the
    *i*ₖ-th row, as illustrated in Figures 2 and 3.
  - For this representation, the maximum number of checks that can occur is *q*(*f*) = *N*(*N* − 1)/2 and the minimum is
    *q*(*f*) = 0.
- **Operators**
  - Crossover: generate two new candidate solutions from the combination of two parent chromosomes. The generated
    candidate solutions must be valid permutations.
  - Mutation: randomly select two positions of a chromosome (permutation) and exchange their values.
- **Parent selection:** tournament selection.
- **Stop criterion:** stop when an optimal condition is found, i.e. *q*(*f*) = 0, or when a maximum number of generations has
  been reached.

<p align="center">
  <img src="docs/assignment/phenotype.jpg" alt="Chessboard with one queen per column"><br>
  <sub>Figure 2: phenotype of a candidate solution.</sub>
</p>
<p align="center">
  <img src="docs/assignment/genotype.jpg" alt="The same configuration as a list of rows"><br>
  <sub>Figure 3: genotype of the phenotype in Figure 2.</sub>
</p>

**Task.** Implement a GA for the *N*-queens problem on a fixed 8×8 board. Check in how many generations, on average,
your algorithm reaches the best solution. Illustrate with graphs and/or tables. You are free to modify or add other forms of
selection, crossover and mutation.

</details>

<details open>
<summary><b>Assignment 2: the Rastrigin function</b></summary>

The Rastrigin function is a non-convex function used to evaluate the performance of optimization algorithms. It was
initially proposed by Rastrigin [1] as a two-dimensional function and later generalized by Mühlenbein et al. [2].

**Task.** Implement a GA and apply it to minimize the Rastrigin function with *n* = 10 variables:

```math
f(\mathbf{x}) = 10 n + \sum_{i=1}^{n} \left[ x_i^2 - 10 \cos(2 \pi x_i) \right]
```

with $x_i \in [-5.12, 5.12]$. The global minimum is $\mathbf{x}^* = \mathbf{0}$, where $f(\mathbf{x}^*) = 0$. The GA must have
the following characteristics:

1. Representation of the variables using binary codification.
2. Selection of individuals by roulette wheel with 50 % probability and by tournament with 50 % probability.
3. Crossover: one cutoff point per variable.
4. Mutation: bit flip.
5. Other operators are free to use.

Define the values of the hyperparameters *pc* and *pm*, or adjust them dynamically. The computational budget is 10,000
fitness function evaluations.

The input and output must follow this statement: `[x*, f*] = firstname_lastname[nvar, ncal]`, where `x*` is the vector with the
variables of the best individual, `f*` is the fitness function evaluated at `x*`, `ncal` is the total number of calls (or
evaluations) of the fitness function and `nvar` is the number of decision variables.

</details>

<details open>
<summary><b>Submission rules</b></summary>

- Submit a single Jupyter (IPython) notebook with both problems. It has to include all the code (with appropriate
  comments) necessary to run all the experiments, and present the results using text, plots, explanations of what has been
  done and the interpretation of the results.
- The implementation, the results achieved for both problems and the organization of the notebook are evaluated. The teaching
  assistant has to be able to reproduce all the experiments simply by running all the notebook cells in order.
- The parameters of both problems must be set so that the entire notebook works normally. Input and output should be
  presented very explicitly.

</details>

### References

1. L. A. Rastrigin. *Systems of extremal control*. Nauka, 1974.
2. H. Mühlenbein, M. Schomisch and J. Born. The parallel genetic algorithm as function optimizer. *Parallel Computing*,
   17, 1991.
3. A. E. Eiben and J. E. Smith. *Introduction to Evolutionary Computing*. Springer, 2003.

## License

MIT, see [LICENSE](LICENSE).
