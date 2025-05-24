## Introduction to Probability and Statistics

## Probability
- Helping making smart guesses
- Helps machine handle uncertainty

## Statistics
- Learning from data
- Understanding the data
- Identify the trend or pattern
- Make decisions 

## Probability
- A way to measure how likely an event is to occur
- Probability between $[0, 1]$
- 0 - Impossible Event
- 1 - Sure Event

### Random Variable
- a way to assign numbers to outcome of a random experiment

### Expected Value
- The average result/outcome over time 

## Probability Distributions

### Bernoulli's Distribution
- $P(X = x) = p^x (1 - p)^{1 - x}$ where x belongs to ${0, 1}$
- Here p is probability for success and (1 - p) is probability for failure.

### Binomial Distribution
- $P(X = k) =  ^nC_k p^k (1 - p)^{n - k}$
- n - no of trials
- k - no of successes
- p - probability of success

### Multinomial Distribution
- $P(X_1 = x_1, X_2 = x_2, ..., X_k = x_k) = \frac{n!}{x_1!x_2!...x_k!}p_1^{x_1}p_2^{x_2}p_3^{x_3}...p_k^{x_k}$

### Normal (Gaussian) Distribution
- $f(x) = \frac{1}{2\pi\sigma^2}e^{\frac{(n-\mu)^2}{2\sigma^2}}$\
- $\mu$ - mean
- $\sigma$ - standard deviation

### Multivariate Gaussian Distribution
- Continuous distribution
- $f(x) = \frac{1}{(2\pi)^{k/2}|\Sigma|^{1/2}}e^{-1/2(x-\mu)^T\Sigma^{-1}(x-\mu)}$
- similar to gaussian distribution, but we have to deal with multiple values
- 