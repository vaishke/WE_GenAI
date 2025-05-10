# 12 March Class Notes

## Basic Machine Learning Framework

> **y = f(x)**
>
> y is output
>
> f is the prediction function
>
> x is input
- **Training**: Given a training set, we estimate the prediction function, f() by minimizing the prediction error.
- **Testing**: Apply f(W,.) function to unknown test sample x and predicted value (output) is y.
- Primary problem is to find parameters, W.

## Feature Extraction

+ Features are dimensions.
+ **Tensor** - Multi-dimensional array.
+ Examples:
    + Spam detection
        + Features: common words like buy, sell, rent, etc;
        + Possible outputs: spam or not spam
    + Medical Diagnosis
        + Features: History, Symptoms, Medical Reports, etc
        + Possible Outputs: Ill, Not Ill
    + Loan Approval
    + Good or Bad tweets
        + Features: No of likes, retweets, comments, etc
        + Possible outputs: Positive tweet, Negative tweet
    + Product recommendation
        + Feature: product review, customer, purchase history, etc
        + Possible outputs: Likely to buy, Unlikely to buy
    + Face recognition
        + Feature: bear or no beard, distance between eyes, color of eyes, etc
        + Possible outputs: it is person A, not person A
    + Audio Recognition
        + Feature: amplitude, pitch, energy per frequency, etc
        + Possible outputs: Audio of person A, not audio of person A


## ML's role in large system software

ML can be an intelligent block in a large system.
![Large System with ML model](/C2_12_March/image.png)

##