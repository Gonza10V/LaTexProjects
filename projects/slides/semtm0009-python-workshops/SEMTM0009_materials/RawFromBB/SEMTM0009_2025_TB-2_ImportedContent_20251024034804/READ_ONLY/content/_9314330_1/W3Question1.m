data = readtable("Question1_ContactSurveyData.csv");

%The contact rate between groups is the average contacts made between the
%two groups divided by the propotion of the popoulation in the group being
%contact. Think of it as rate per capota for the group transmitting.
%Normally to make it a transmission matrix we would mupltiply by some
%constant beta but we are assuming beta = 1

% record the number of conacts in each group reported by the participants 
% split by the group of the participant:
% between ID and ID, between NID and NID, between ID and NID, 
% and between NID and ID.
ID_IDvec = [];
NID_NIDvec = [];
ID_NIDvec = [];
NID_IDvec = [];

for i = 1:height(data)
    numConti = data.NumberOfContacts(i);
    if data.UserStatus(i) == "ID"
        numIDcont = sum(data{i, 4:(numConti+3)});
        ID_IDvec = [ID_IDvec, numIDcont];
        ID_NIDvec = [ID_NIDvec, numConti - numIDcont];
    else
        numIDcont = sum(data{i, 4:(numConti+3)});
        NID_IDvec = [NID_IDvec, numIDcont];
        NID_NIDvec = [NID_NIDvec, numConti - numIDcont];
    end
end
N = height(data);
numID = sum(data.UserStatus == "ID");
numNID = N - numID;

propID = numID/N;
propNID = numNID/N;

ID_ID = sum(ID_IDvec);
NID_NID = sum(NID_NIDvec);
ID_NID = sum(ID_NIDvec);
NID_ID = sum(NID_IDvec);

C =  [ID_ID ID_NID
    NID_ID NID_NID];

Beta = C .* [1/(propID*propID) 1/(propID*propNID)
    1/(propID*propNID) 1/(propNID*propNID)] * 1/N;

%%% d) resolving the off-diagonal %%%
symBeta = (Beta + Beta')./2;

%writematrix(symBeta, "fullSurveryContactMatric.csv")

