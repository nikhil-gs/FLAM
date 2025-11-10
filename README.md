# FLAM
The following problem was solved using DESMOS graph editor as per the instructions. 
The README file consists of all the equations, unknown variables and explainations

Equations: 
        x\left(t\right)\ =\ t\cos\left(a_{r}\right)\ -\ e^{\left(M\cdot\left|t\right|\right)}\ \cdot\ \sin\left(0.3\cdot t\right)\ \cdot\ \sin\left(a_{r}\right)\ +\ X

        y\left(t\right)\ =\ 42\ +\ t\sin\left(a_{r}\right)\ +\ e^{\left(M\ \cdot\left|t\right|\right)}\ \sin\left(0.3t\right)\cos\left(a_{r}\right)

Unknown variables

        Theta = 28.12 Degrees
        X = 54.9
        M = 0.0214


Explaination
        Solution Approach
1. Data Handling

I parsed your xy_data.csv to get the list of 
(x,y) points.

The data points are assumed to correspond to uniformly spaced t in the range 6 to 60.

2. Mathematical Modeling

I coded the parametric equations for x(t) and y(t) to obtain Theta,M,X

I set up an L1 loss function: sum the absolute difference between each true (x,y) data point and each predicted (x,y) point from the parametric equations.

3. Optimization

Used numerical optimization (L-BFGS-B algorithm) to find the best-fit values for θ,M,X that minimize the L1 loss. Bounded the parameters as required by the problem.

4. Results

The optimization converged to:
θ≈28.12∘, M≈0.0214, X≈54.90 with an L1 loss of roughly 37,865.

5. Visualization

These values allow you to plot the curve with tools like Desmos or Python/Matplotlib, and visually compare (or numerically score) your curve-fit against the provided data.


Where the Solution Comes From
The approach is entirely based on your problem instructions and data, using standard mathematical and optimization methods.

The algorithm (L-BFGS-B) and curve fitting are standard in data science and engineering.

No external formula, textbook, or specific previous answer was used; the solution is a direct application of your given equations, using numerical and computational techniques appropriate for this type of "best-fit unknowns" question.

If you want to give credit for method and assistance:

Comet/Perplexity AI for workflow guidance and fitting methodology

Standard references for curve fitting: "Scipy Optimize" documentation (https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) and parametric curve fitting tutorials