# Introduction to GenAI

- Given data, we are trying to find f(x) using some algorithms.
- Pattern 1: 1, 3, 9, 19, 33, ... the next number is 51 (2x^2 + 1)
- Pattern 2: 0.99, 3.02, 9.00, 18.98, 33.02, ... the next number might be 51 but not sure because data is not precise
- If data given to any ML algorithm is not precise, the "confidence" will become less though we have an answer.

- Consider a series of 2D points: (1, 3), (2, 6), (3, 9), (4, 12), ... the next point is (4, 12) and the function in this case is f(x) = 3x

### What makes a dimension?
- If the numbers are "uncertain": noise in measurements or missing values
- If numbers are not "simple" nos: 2D or 3D points, 100 dimensional points

### More patterns
- {7, 26, 17, 11, 25, 32, 5, 8, 92}
- Unsupervised learning, how can we divide this set of numbers to two sets?
- It can be divided based on odd or even, or any other mechanism

### 
- Supervised learning, given positive cases = {8.5, 9.2, 7.4, 7.8} and negative cases = {15, 14.9, 14.2, 13.8}
- Samples and labels are given in supervised learning.
- Every sample is associated with a label
- Data + interpretations (x, y) = (sample, label)
- So for a given sample and its label, we should be able to label new samples

###
- Finding optimal parameters -> training
- Example: Given medical records, predict presence of Malaria
- Performance is measured by how it performs on unseen data
- Given data and its label we need to find a function, so when we have a new data point we should be able to predict the label correctly

### Feature extraction

- Find x corresponding to an entity. Let denote by I
- Find a parameterized function f, which can make the right predictions and predictions be denoted by y.

###

- In a ML algorithm, we try to find a program which could've generated the given data and this program should be able to be run on future data.
- This program should've learnt patterns inherent on past data.
- Data(X) + Output(Y) -> Computer -> Program
- Linear regression: 
- The Algorithm is trying to optimize the parameters, so that the algorithm performs well on the test data.
- f(w, x) = w_0 + w_1x_1 + w_2x_2 + w_3x_3 + ... + w_nx_n
- Line-fitting or Curve-fitting: fitting a line in n dimensions such that the data points are as close to the line as possible
- Bias and variance: 
- Over-fitting: Creating a model that works only for the given training data
- Under-fitting: 

###
- Supervised learning algorithms:
k-nearest neighbours