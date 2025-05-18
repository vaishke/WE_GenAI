## Title

### Applications of Matrices and Decompositions
- Neural Networks:
  - weights: matrices
  - Weights $\rarr$ Math Engine $\rarr$ Output
  - Recognizes Patterns
- Recommendation Systems: 
  - Stores User Preferences in a matrix
  - Row: Users, Col: Movies & Values (watching time) = rating
  - Using SVD, to break the matrix into smaller pieces and help system to identify the hidden pattern
- Dimensionality Reduction
  - SVD better choice than LU, QR for dimensionality reduction
- Data Compression


## Norms

- It is  a way to measure the "size" or "length" of a vector.
- Tells how much magnitude a vector has.

### Types of Norms
- L1 Norm
- L2 Norm
- L∞ Norm

### L1 Norm
- "walking distance" - Total no of steps taken
- It is also known as "Manhattan Norm"
- $||x_1||=\frac{\Sigma|x_i|}{\Sigma|x_i-y_i|}$
- The sum of absolute values of all vector elements

### L2 Norm
- "straight line distance" - Shortest path between 2 points
- Also known as "Euclidean Distance"
- $||x_1||=\frac{\Sigma|x_i^2|}{\sqrt{\Sigma(x_i-y_i)^2}}$

### L∞ Norm
- Maximum steps in any one direction
- Also known as "Max Norm"
- $||x_∞|| = max|x_i|$

### Cosine Similarity

- Measure the angle between two vectors instead of their magnitude
- $cos\theta = \frac{A.B}{||A||_2||B||_2}$

### Application of Norm
- L1 Norm
  - To cover sparse data
  - Lasso Regression
- L2 Norm
  - Distance measurement Eg: KNN, SVM
- L∞ Norm
  - Where Extreme Values are important (Robust Optimization)
- Cosine Similarity
  - Angle between two vectors
  - Text Similarity/Compression


## Positive Definite Matrices

- A symmetric matrix where $x^TAx > 0$ for all non-zero vector x.

### Key Properties:
- All eigen values are positive.
- All leading principal minors have positive determinant
- Mostly used in Convex Optimization

### Hessian Matrix
- Square matrix of 2nd order partial derivatives of a function.
- Tells us about curvature
- Mostly used in Optimization, to find maxima or minima
- f(x_1, y_1), H = 
- If positive definite, then function has a local minimum. (convex)
- If negative definite, the function has a local maximum. (concave)
- If indefinite result, the function has a saddle point. (neither max nor min)