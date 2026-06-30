# Processed Data

This folder is intended for cleaned or transformed datasets generated from the notebook.

The cleaned dataframe contains the following main columns:

| Column | Description |
|---|---|
| sentiment | Binary sentiment label: 0 = negative, 1 = positive |
| ids | Tweet ID |
| day | Day of the week extracted from the date |
| date | Cleaned date |
| time | Cleaned time |
| user | Twitter username |
| tweet | Original tweet text |
| cleaned_tweet | Preprocessed tweet text |

Large processed files should not be committed to GitHub. Only schema examples or small samples should be uploaded.
