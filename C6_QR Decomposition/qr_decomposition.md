## QR Decomposition

Here the given matrix (A) is decomposed into Orthogonal matrix (Q) and upper triangular matrix (R).

Orthogonal matrix is that matrix where, $QQ^T = I$

**Example:** $A =  \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$ Find Q and R.

**Solution:**

**Step 1: calculate the first column of $q_1$** 

$a_{1} = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$

find its norm = $||a_1|| = \sqrt{1^2 + 1^2} = \sqrt{2}$

normalize $a_1$,

$q_1 = \frac{q_1}{||a_1||} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ 1 \end{bmatrix} = \begin{bmatrix} \frac{1}{ \sqrt{2}} \\ \frac{1}{\sqrt{2}} \end{bmatrix}$

$a_{2} = \begin{bmatrix} 1 \\ -1 \end{bmatrix}$

project $a_2$ into $q_1$

$proj_{q_1}(a_2) = (q_1^Ta_2)q_1 = 0$

$q_1^T = \begin{bmatrix} \frac{1}{ \sqrt{2}} \\ \frac{1}{\sqrt{2}} \end{bmatrix}$

$q_1^T = \frac{1}{\sqrt{2}} * 1 + \frac{1}{\sqrt{2}} * -1$

as $proj_{q_1}(a_2) = 0$, $a_2$ is already orthogonal to $q_1$,

$q_2 = \frac{a_2}{||a_2||} = \frac{1}{\sqrt{2}} \begin{bmatrix} 1 \\ -1 \end{bmatrix} = \begin{bmatrix} \frac{1}{ \sqrt{2}} \\ -\frac{1}{\sqrt{2}} \end{bmatrix}$


$Q = \begin{bmatrix} \frac{1}{ \sqrt{2}} & \frac{1}{ \sqrt{2}} \\ \frac{1}{\sqrt{2}} & -\frac{1}{ \sqrt{2}} \end{bmatrix}$

**Step 2: calculate $R$** 

$A = QR \rArr R = Q^TA$

$$
\begin{bmatrix} 
\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} \\
\frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{2}} 
\end{bmatrix}
\begin{bmatrix} 
1 & 1 \\
1 & -1 
\end{bmatrix}
=
\begin{bmatrix} 
\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}} \\
\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} 
\end{bmatrix}
=
\begin{bmatrix} 
\sqrt{2} & 0 \\
0 & \sqrt{2} 
\end{bmatrix}
$$
