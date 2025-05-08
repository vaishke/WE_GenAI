# Introduction to Linear Algebra

### Why is Linear Algebra important in Machine Learning?
- ML is just fancy math on Data
- Everything in ML is just a matrix or vector
- Speeding up Calculations with LA

### Real Life Applications of LA in ML
- Self Driving Car -> Detecting Lanes, Pedestrians
- Speech Recognition -> Converts audio to mathematical representations
- ChatGPT & Google Translate -> Vector Embeddings

### Intro
- Vector: Simply a list of numbers that represent an direction and magnitude
- Eg: v = (v1, v2, v3)

### Basic Vector Operations

1) Addition: a = (2, 3), b = (1, 4) then a + b = (2 + 1, 3 + 4) = (3, 7)
2) Scalar Multiplication: v = (2, 3) then 3v = (3 * 2, 3 * 3) = (6, 9)
3) Dot Product: $a.b = a_1.b_1 + a_2.b_2 + a_3.b_3$

### Matrix
- Rectangular arrangement of numbers in rows and columns 

#### Types of Matrices
* Square Matrix: No of rows = No of cols
* Diagonal Matrix: Only the diagonal elements are non zero
* Identity Matrix: Diagonal elements are 1, others are 0
* Symmetric matrix: a square matrix which is equal to its transpose ($A = A^T$)

#### Matrix Operations
* Addition ($A + B$)
* Multiplication ($A * B$)
* Transpose ($A^T$)
* Inverse ($A-1$)

### Linear Transformation
* Functions that take vector as input and produce the transformed vector as output but after preserving the lines and the origin
* Along with matrices helps in geometric operations like scaling rotation, translation, etc
* Function that maps a vector x to another vector Ax : $T(x) = Ax$


#### Types of Transformations

**1) Rotation**
- Rotates a vector around the origin through an angle $\theta$
- $ R(\theta) = \begin{bmatrix} cos\theta & -sin\theta \\ sin\theta & cos\theta \end{bmatrix} $

**2) Scaling**
- Resizing a vector
- For increasing or decreasing the size of an object
- $ S(S_x, S_y) = \begin{bmatrix} S_x & 0 \\ 0 & S_y \end{bmatrix} $
- Eg: Zoom in and Zoom out

**3) Translation**
- Shifting a vector upto a certain distance
- Moving a vector from one position to another without changing it direction
- $ T(x, y) = \begin{bmatrix} 1 & 0 & t_x \\ 0 & 1 & t_y \\ 0 & 0 & 1 \end{bmatrix}$