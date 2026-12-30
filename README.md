# Credit Risk Modelling

[![CI](https://github.com/salvatoreLbr/credit-risk-modelling/actions/workflows/ci.yml/badge.svg)](https://github.com/salvatoreLbr/credit-risk-modelling/actions/workflows/ci.yml)

Python implementations of credit-risk models, with a small Streamlit app (Italian and English)
that introduces the main concepts. The project follows the book *Credit-Risk Modelling* by
David Jamieson Bolder.

Parts of the code are a rework of
[djbolder/credit-risk-modelling](https://github.com/djbolder/credit-risk-modelling) (GPL v3),
which also provides the sample data in `static/data`.

It currently covers the **independent-default binomial model**: how much can a loan portfolio
lose if each counterparty defaults independently of the others?

## The model

Take $N$ counterparties, each with default probability $p$ and exposure $c$. The number of
defaults $D$ follows a binomial distribution and the portfolio loss is $L = cD$:

$$P(D = k) = \binom{N}{k} p^k (1 - p)^{N - k}$$

Two measures describe the tail of the loss distribution at confidence level $\alpha$:

- **Value at Risk (VaR)**: the smallest loss whose cumulative probability reaches $\alpha$.
- **Expected Shortfall (ES)**: the average loss over the worst $1 - \alpha$ of outcomes.

$$\mathrm{VaR}_\alpha = \min\{\ell : P(L \le \ell) \ge \alpha\} \qquad
\mathrm{ES}_\alpha = \frac{1}{1 - \alpha} \int_\alpha^1 \mathrm{VaR}_u \, du$$

Both are computed in two ways:

- **Analytically**, from the exact binomial distribution, with the same $p$ and $c$ for everyone.
- **By Monte Carlo simulation**, which also allows a different $p$ and $c$ for each counterparty.

## Results

With 100 counterparties, $p$ = 1%, an exposure of 10 each and 1,000,000 simulations, the two
methods agree:

| Confidence level | VaR (analytic) | VaR (simulation) | ES (analytic) | ES (simulation) |
|---|---|---|---|---|
| 95% | 30 | 30 | 34.48 | 34.51 |
| 99% | 40 | 40 | 44.05 | 44.07 |
| 99.9% | 50 | 50 | 56.15 | 56.02 |

The expected loss is only 10: the capital needed to survive a bad year is driven by the tail.

## Getting started

You need Python 3.10 or later and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/salvatoreLbr/credit-risk-modelling.git
cd credit-risk-modelling
uv sync
```

Start the web app:

```bash
make webapp
```

Run the example, which prints the risk measures and plots the loss distribution. The simulation
needs about 2 GB of free memory:

```bash
uv run python src/credit_risk_modelling/main.py
```

Or use the functions directly:

```python
from credit_risk_modelling.distributions.binomial import (
    independent_binomial_loss_distribution_analytic,
)
from credit_risk_modelling.metrics.risk_measures import compute_risk_measure_analytic

pmf, cdf = independent_binomial_loss_distribution_analytic(N=100, p=0.01)
var, es = compute_risk_measure_analytic(N=100, alpha=0.95, pmf=pmf, cdf=cdf, c=10)
print(f"VaR: {var:.2f}, ES: {es:.2f}")  # VaR: 30.00, ES: 34.48
```

## Project structure

```text
src/credit_risk_modelling/
├── distributions/   # loss distributions, analytic and simulated
├── metrics/         # expected loss, VaR and expected shortfall
├── charts/          # density and cumulative distribution charts
├── pages/           # Streamlit pages
├── front_end/       # sidebar and language selection
├── lang/            # Italian and English texts
├── data.py          # sample portfolio loading
├── app.py           # web app entry point
└── main.py          # command-line example
static/data/         # sample default probabilities and exposures
tests/               # unit tests and app tests
```

## Development

```bash
make lint   # format and lint with ruff
make test   # run the tests and update the coverage below
```

The tests check the analytic results against the binomial formula, a hand-computed example and
the simulation. CI runs them on Python 3.10, 3.12 and 3.14.

## Limitations and next steps

- Defaults are independent. In reality they cluster in downturns, so this model understates tail
  risk. Models with default dependence are the natural next step.
- Losses equal the full exposure: recoveries are not modelled.
- The web app shows a fixed sample portfolio. Choosing the portfolio and the confidence level is
  only possible from Python.

## License

Copyright (C) 2023-2026 Salvatore Albore. Released under the
[GNU General Public License v3](LICENSE).

This project is a modified version of parts of
[djbolder/credit-risk-modelling](https://github.com/djbolder/credit-risk-modelling) by David
Jamieson Bolder, reworked since January 2023. The original code and the sample data are also
under the GPL v3.
