%read in the incidence data
incidenceData = readmatrix("Question1B_IncidenceData1.csv");

%Set parameters
mu = 1/(365*70);
gamma = 1/14;
R0true = 5;

infectiousPeriod = 1/gamma;
propData = 1; %change to 1/2 when using half the data 
idx = 1:(round(length(incidenceData)*propData));

prevalence = movsum(incidenceData(idx), [infectiousPeriod-1, 0]);

exponentialModel = @(params, t) params(1) * exp(params(2) * t);
%Initial guesses could affect the result. Gradient decent moethods are
%vulnerable to local minimum. Try using many random inital guesses and
%plotting the R0s you get out.
initialGuess = [1, (gamma + mu)*(R0true - 1)];

t = linspace(0,length(idx)-1, length(idx));

fittedParams = lsqcurvefit(exponentialModel, initialGuess, t, prevalence(idx)');

fittedCurve = fittedParams(1) * exp(fittedParams(2) * t);

R0est = fittedParams(2)/(gamma + mu) + 1;

% Plot the data and the fitted curve
figure;
plot(t, prevalence(idx), 'b.', 'DisplayName', 'Rolling Sum'); 
hold on;
plot(t, fittedCurve, 'r-', 'LineWidth', 2, 'DisplayName', 'Fitted Exponential Curve');
legend('show');
xlabel('Time (days)');
ylabel('Preverlance');
title('Exponential Curve Fit');
hold off;
