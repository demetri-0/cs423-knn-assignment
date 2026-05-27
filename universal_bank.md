## 7.2 Personal Loan Acceptance

Universal Bank is a relatively young bank growing rapidly in terms of overall customer acquisition. The majority of these customers are liability customers (depositors) with varying sizes of relationship with the bank. The customer base of asset customers (borrowers) is quite small, and the bank is interested in expanding this base rapidly to bring in more loan business. In particular, it wants to explore ways of converting its liability customers to personal loan customers (while retaining them as depositors).

A campaign that the bank ran last year for liability customers showed a healthy conversion rate of over 9% success. This has encouraged the retail marketing department to devise smarter campaigns with better target marketing. The goal is to use k-NN to predict whether a new customer will accept a loan offer. This will serve as the basis for the design of a new campaign.

The dataset `UniversalBank.csv` contains data on 5000 customers. The data include customer demographic information (age, income, etc.), the customerâ€™s relationship with the bank (mortgage, securities account, etc.), and the customer response to the last personal loan campaign (Personal Loan). Among these 5000 customers, only 480 (= 9.6%) accepted the personal loan that was offered to them in the earlier campaign.

Partition the data into training (60%) and holdout (40%) sets.

### a.
Consider the following customer:

- Age = 40  
- Experience = 10  
- Income = 84  
- Family = 2  
- CCAvg = 2  
- Education = 2  
- Mortgage = 0  
- Securities Account = 0  
- CD Account = 0  
- Online = 1  
- Credit Card = 1  

Perform a k-NN classification with all predictors except ID and ZIP code using `k = 1`.

Remember to convert categorical predictors with more than two categories using one-hot encoding in a preprocessing step. Use the default cutoff value of 0.5.

How would this customer be classified?

### b.
What is a choice of `k` that balances between overfitting and ignoring the predictor information? Use 5-fold cross-validation to find the best `k`.

### c.
Show the confusion matrix for the holdout data that results from using the best `k`. What performance metrics can you derive from this matrix? What do each one of them tell you about the performance of your classifier?

### d.
Consider the following customer:

- Age = 40  
- Experience = 10  
- Income = 84  
- Family = 2  
- CCAvg = 2  
- Education = 2  
- Mortgage = 0  
- Securities Account = 0  
- CD Account = 0  
- Online = 1  
- Credit Card = 1  

Classify the customer using the best `k`.