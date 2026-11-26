surveyData = readtable("Question1_ContactSurveyData.csv");
numContactsData = readtable("Question1_numContactData.csv");

contactMatrix = readmatrix("fullSurveryContactMatric.csv");

%%% Measuring Asortativity in the Original Transimission Matrix %%%
propID = sum(surveyData.UserStatus == "ID")/height(surveyData);
propNID = sum(surveyData.UserStatus == "NID")/height(surveyData);

propVec = [propID, propNID];

potentialMatrix = [NaN NaN
    NaN NaN];

for i = 1:2 
    for j = 1:2
        potentialMatrix(i,j) = contactMatrix(i,j)*propVec(i);
    end
end

relativeTransMatrix = [NaN NaN
    NaN NaN];

for i = 1:2 
    for j = 1:2
        relativeTransMatrix(i,j) = potentialMatrix(i,j)/sum(potentialMatrix(i,:));
    end
end

Q = (relativeTransMatrix(1,1) + relativeTransMatrix(2,2) - 1)/(2-1);

%%% Applying the assortativity to Proportional Matrix %%%

avgIDContacts = mean(numContactsData.NumberOfContacts(numContactsData.UserStatus == "ID"));
avgNIDContacts = mean(numContactsData.NumberOfContacts(numContactsData.UserStatus == "NID"));

propID = sum(numContactsData.UserStatus == "ID")/height(numContactsData);
propNID = sum(numContactsData.UserStatus == "NID")/height(numContactsData);

AvgTotContacts = avgIDContacts * propID + avgNIDContacts * propNID;

r = [NaN NaN
    NaN NaN];

contVec = [avgIDContacts, avgNIDContacts];
propVec = [propID, propNID];

for i = 1:2
    for j = 1:2
        if i == j 
            r(i,j) = Q * contVec(i)/propVec(i) +  (1 - Q) * contVec(i)*contVec(j)/AvgTotContacts;
        else
            r(i,j) = (1 - Q) * contVec(i)*contVec(j)/AvgTotContacts;
        end
        
    end
end




