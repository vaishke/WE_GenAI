## Introduction to LU Decomposition

### How does your phone unlock with facial recognition?
- Step 1: Capturing image as a matrix
- Step 2: Feature extraction using matrix operations (filters)
- Step 3: Dimension Reduction using Singular Value Decomposition (SVD)
- Step 4: Matching Faces

It compares the stored face with the new face with matrix distance.

### LU Decomposition (Lower-Upper Factorisation)
- Break down a square matrix to a lower triangular and upper triangular matrix.
- Why use LU decomposition?
    - Solves linear equation effectively $ Ax = LUx $
    - Speeds up the calculation
    - Helpful in case of matrix inversion

Example: $ x_1 + x_2 + x_3 = 1, 3x_1 + x_2 - 3x_3 = 5, x_1 - 2x_2 - 5x_3 = 10 $

Solution: 

$Ax = B$

$ \begin{bmatrix} 1 & 1 & 1 \\ 3 & 1 & -3 \\ 1 & -2 & -5 \end{bmatrix}  \begin{bmatrix} x \\ y \\ z \end{bmatrix} = \begin{bmatrix} 1 \\ 5 \\ 10 \end{bmatrix}$

Step 1: $LU = A$

$ \begin{bmatrix} 1 & 0 & 0 \\ l_{21} & 1 & 0 \\ l_{31} & l_{32} & 1 \end{bmatrix}  \begin{bmatrix} u_{11} & u_{12} & u_{13} \\ 0 & u_{22} & u_{23} \\ 0 & 0 & u_{33} \end{bmatrix} = \begin{bmatrix} 1 & 1 & 1 \\ 3 & 1 & -3 \\ 1 & -2 & -5 \end{bmatrix}$

![solving for LU](1000070671.jpg)

Step 2: 

$Ax = B \rArr LUx = B$

Let $Ux = y \rArr Ly = B$

Step 3:

![](unnamed.jpg)

Step 4:

![](unnamed-1.jpg)