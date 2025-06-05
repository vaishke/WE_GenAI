# Descriptive Statistics

## Measures for Cental Tendency

### Mean
- Average value
- $\mu = \frac{1}{n}\sum_{i = 1}^{n}x$

### Median
- Middle Value
- if n is odd $\rarr$ middle value
- if n is even $\rarr$ average of middle 2 values

### Mode
- Most frequently occuring values

## Measures of Dispersion

### Variance
- Average of squared deviations from mean 
- $\sigma^2 = \frac{1}{n}\sum_{i=1}^{n}(x_i - \mu)^2$

### Standard Deviation
- Square root of variance
- $\sigma = \sqrt{\sigma^2}$

### Quantiles
- Value below which a fraction q of the data lies.
- **Quartiles:**
  - Q1 - $25^{th}$ percentile
  - Q2 - $50^{th}$ percentile
  - Q3 - $75^{th}$ percentile

### Percentiles
- Value below which k% of observation is false/lies.


## Variance
- Measures how far each number is from the mean.
- tells "how speard out the data is"
Eg:

A = [78, 79, 80, 81, 82], B = [60, 70, 80, 90, 100]

$\mu_A$ = 80 and $\mu_B$ = 80, but the distance between the values of B is greater than the values of A. So the values of A have a lower variance.

## Standard Deviation
- Square root of variance.
- Tells about the distance of each element from its mean.
- It's more generalised than Variance.
- Eg: In terms of percentile, your score is 80%. 
  - You scored better than 80% of the test-takers or are among the top 10%
- In terms of Quartiles, score is Q1, 25th percentile. (Any value <= 25)


# Statistical Inference
- Drawing conclusions from data
- Given 1 billion records (population) to analyse, 10000 records (sample) are taken. 

## Test of Hypothesis
- A way to test a claim about a population using a sample of the population
- Null Hypothesis ($H_0$): claim is true
- Alternate Hypothesis ($H_1$): claim is false
- Goal: To test a claim of a population parameter. $H_0$ says the claim is correct and $H_1$ says the claim is false ie
  - Null Hypothesis: $H_0$: $\mu = \mu_0$
  - Alternate Hypothesis: $H_1$: $\mu \neq \mu_0$

### p-Value
- Probability of getting the observed result if $H_0$ is true.
- if p < 0.05, then $H_0$ is rejected. Otherwise it is accepted.

## Confidence Intervals
- Range os values that contain the true value.
- $CI = \bar{x} \pm t_{\alpha/2}.\frac{s}{\sqrt{n}}$
- $t_{\alpha/2}$ - critical value from t-distribution
- $\bar{x}$ - mean
- s - sample's std. deviation
- n - sample size

## Baye's Theorem
- $P(\frac{A}{B}) = \frac{P(\frac{B}{A})P(A)}{P(B)}$
- Prior probability + likelihood + posterior probability

### Bayesian Inference
- $P(\theta)$ = prior belief
- $P(\frac{Data}{\theta})$
- $P(\frac{\theta}{Data})$ = posterior result