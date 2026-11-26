Qc = 0.02;
tau = 1/14;
d = 1/5;
R0d = 1.3158;

R0 = 5;

myFun = @(R0dd, Qc, tau, d) 1 - 1/(R0dd) - 1/R0dd * log(R0dd) - Qc*tau/d;

fun = @(R0dd) myFun(R0dd, Qc, tau, d);

initialGuess = R0d;

R0ddEst = fzero(fun, initialGuess);

p = 1 - R0ddEst/R0d;

%%% For 1c %%%
pFull = 1 - 1/R0d;

pOnly = 1 - 1/R0;