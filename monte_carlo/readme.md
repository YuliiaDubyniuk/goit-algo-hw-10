## Monte-Carlo integration method

The Monte-Carlo sampling integration method was employed to estimate the definite integral of the Gaussian function f(x) = exp(-x^2) over the interval [0,2].

The image below contains average results of the 5 simulations for different numbers of randomly generated points.

![alt text](image.png)

Results show that the accuracy of the integral estimate consistently improved (the error decreased) as the total number of sampling points was increased from 100 to 100000. The simulation confirmed that a larger number of points yields an estimate closer to the precise value calculated by the scipy.integrate.quad function. For the largest run of 100000 points, the Monte-Carlo estimate achieved the lowest error, validating its effectiveness as a probabilistic technique for numerical integration.
