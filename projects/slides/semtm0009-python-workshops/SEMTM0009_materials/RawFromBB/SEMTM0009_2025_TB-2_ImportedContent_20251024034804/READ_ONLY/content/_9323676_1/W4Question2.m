%%% random vaccination %%%

Beta = [1 0.1
    0.1 0.2];

gamma = 1/10;
mu = 1/(70*365);

nH = 0.2;
nL = 0.8;

R = Beta./(gamma + mu) .* [nH nL]';

R0 = max(eig(R));

pc = 1 - 1/R0;



%%%% Targetted Vaccination %%%%
minVacination = 1 - (gamma + mu)/(Beta(1,1)*nH);

pHs = linspace(minVacination, 1, 100);
pLs = zeros([1, length(pHs)]);

for i = 1:length(pHs)
    pLs(i) = findThresPL(Beta, gamma, mu, pHs(i), nH, nL);
end


totalVac = nH*pHs + nL*pLs;

optimalPH = pHs(totalVac == min(totalVac));
optimalPL = pLs(totalVac == min(totalVac));


function thresPL = findThresPL(Beta, gamma, mu, pH, nH, nL)
    thresPL = fzero(@(pL) seperateVacR0(pL, pH, Beta, gamma, mu, nH, nL) - 1, 0.50);
end

function R0 = seperateVacR0(pL, pH, Beta, gamma, mu, nH, nL)
    %vacMat = [1 (1 - pL)/(1 - pH)
    %(1 - pH)/(1 - pL) 1];

    Rd = Beta./(gamma + mu) .* [(1 - pH)*nH (1 - pL)*nL]';

    eigenCol = eig(Rd);
    R0 = eigenCol(eigenCol == max(abs(eigenCol)));
end


