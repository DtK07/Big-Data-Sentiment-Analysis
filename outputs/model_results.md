# Model Results

## Dataset Summary

| Item | Value |
|---|---:|
| Total records | 1,600,000 |
| Negative tweets | 800,000 |
| Positive tweets | 800,000 |
| Missing values | 0 |

## Feature Engineering

The model uses a Spark ML pipeline with:

1. Regex tokenization
2. Stopword removal
3. HashingTF
4. IDF
5. Multinomial Naive Bayes classifier

## Evaluation

| Metric | Value |
|---|---:|
| Accuracy | 0.7440 |
| Train-test split | 80:20 |
| Random seed | 42 |

## Additional Findings

- Tweet length had a weak negative correlation with sentiment: -0.0373.
- Sentiment classes were balanced after relabelling positive tweets from 4 to 1.
- TextBlob polarity and subjectivity were calculated on a sampled subset for additional sentiment exploration.
