seroData = readmatrix("Question2_SereologyData.csv");

a = seroData(seroData(:,2) == 0, 1);
b = seroData(seroData(:,2) == 1, 1);


neglogLik = @(mu, a, b, R0) mu*(R0 - 1)*sum(a) - sum(log(1 - exp(-b*mu*(R0-1))));

fun = @(R0) neglogLik(mu, a, b, R0);

initialR0 = 5;

R0LikEst = fminsearch(fun, initialR0);

