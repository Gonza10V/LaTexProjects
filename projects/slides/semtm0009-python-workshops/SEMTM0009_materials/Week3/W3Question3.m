seroData = readtable("Question2_SereologyData.csv");
seroData = renamevars(seroData, ["Var1", "Var2"], ["Age", "Seropositivity"]);

propC = sum(seroData.Age < 18)/height(seroData);
propA = sum(seroData.Age >= 18)/height(seroData);

SC = sum(seroData.Seropositivity(seroData.Age < 18) == 0)/height(seroData);
SA = sum(seroData.Seropositivity(seroData.Age >= 18) == 0)/height(seroData);


mu = 1/(365*70); %assume the average person lives until 70 years
gamma = 1/14; %assume the average infectious period is 14 days

%average time in each class (ignoring)
TC = 18*365;
TA = 1/mu - 18*365;

IC = 1/(gamma*TC) * (propC - SC);
IA = 1/(gamma*TA) * (SC*propA - SA*propC)/propC;

beta1 = (((gamma + mu)*IA - 1/TC*IC)/SA - (gamma + 1/TC)*IC^2/(IA*SC))/(IC - IC^2/IA);
beta2 = (gamma + 1/TC)*IC/(SC*IA) - beta1*IC/IA;
