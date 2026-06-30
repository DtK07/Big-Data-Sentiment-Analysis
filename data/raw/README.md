# Raw Data

Place the Sentiment140 dataset in this folder.

Expected file name:

```text
training_1600000_processed_noemoticon.csv
```

The full dataset is not included in this repository because it is large. The notebook originally loads the file from Databricks DBFS:

```text
dbfs:/FileStore/training_1600000_processed_noemoticon.csv
```

Expected raw columns:

| Column Position | Meaning |
|---:|---|
| 0 | Sentiment label: 0 = negative, 4 = positive |
| 1 | Tweet ID |
| 2 | Tweet date |
| 3 | Query flag |
| 4 | User |
| 5 | Tweet text |
