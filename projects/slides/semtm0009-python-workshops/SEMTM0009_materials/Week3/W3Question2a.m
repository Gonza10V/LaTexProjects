data = readtable("Question1_numContactData.csv");

avgIDContacts = mean(data.NumberOfContacts(data.UserStatus == "ID"));
avgNIDContacts = mean(data.NumberOfContacts(data.UserStatus == "NID"));

propID = sum(data.UserStatus == "ID")/height(data);
propNID = sum(data.UserStatus == "NID")/height(data);

AvgTotContacts = avgIDContacts * propID + avgNIDContacts * propNID;

r = [NaN NaN
    NaN NaN];

contVec = [avgIDContacts, avgNIDContacts];

for i = 1:2
    for j = 1:2
        r(i,j) = contVec(i) * contVec(j)/AvgTotContacts;
    end
end

%%% R0 for c %%%
M = mean(data.NumberOfContacts);
V = (propID*avgIDContacts^2 + propNID*avgNIDContacts^2) - M^2; %var() assumes a normal distribution be careful using it

R0 = 2 * (M^2 + V)/M;