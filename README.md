# Big Data Sentiment Analysis using PySpark

This project performs large-scale sentiment analysis on Twitter data using PySpark in a Databricks environment. The workflow covers data cleaning, exploratory data analysis, feature engineering with TF-IDF, and sentiment classification using a Naive Bayes model.

## Project Overview

The aim of this project is to process and analyse a large Twitter sentiment dataset and build a machine learning model that classifies tweets as negative or positive. The project uses distributed data processing with PySpark, making it suitable for handling large-scale text data.

## Dataset

The project uses the Sentiment140 dataset:

- **File name:** `training_1600000_processed_noemoticon.csv`
- **Size:** 1.6 million tweets
- **Classes:** Negative and positive sentiment
- **Original labels:** `0` for negative and `4` for positive
- **Updated labels used in this project:** `0` for negative and `1` for positive

The full dataset is not included in this repository because of file size. Download it separately and place it inside:

```text
data/raw/training_1600000_processed_noemoticon.csv
```

In the Databricks notebook, the dataset was loaded from:

```text
dbfs:/FileStore/training_1600000_processed_noemoticon.csv
```

## Repository Structure

```text
sentiment-analysis-big-data/
│
├── notebooks/
│   └── Big Data Project - Sentiment Analysis.ipynb
│
├── data/
│   ├── raw/
│   │   ├── README.md
│   │   └── sample_input_schema.csv
│   │
│   └── processed/
│       ├── README.md
│       └── cleaned_output_schema.csv
│
├── outputs/
│   ├── model_results.md
│   └── metrics.json
│
├── src/
│   └── preprocessing_reference.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

- Python
- PySpark
- Databricks
- Spark MLlib
- NLTK
- TextBlob
- Matplotlib
- Pandas

## Workflow

### 1. Data Loading

The dataset is loaded as a CSV file without headers. The original columns are renamed as:

| Original Column | New Column |
|---|---|
| `_c0` | `sentiment` |
| `_c1` | `ids` |
| `_c2` | `date` |
| `_c3` | `flag` |
| `_c4` | `user` |
| `_c5` | `tweet` |

### 2. Data Cleaning

The cleaning process includes:

- Replacing positive sentiment label `4` with `1`
- Checking missing values
- Removing URLs, mentions, hashtags, punctuation, and special characters
- Converting text to lowercase
- Removing stopwords
- Applying lemmatization
- Cleaning and restructuring date and time columns
- Removing unnecessary columns

### 3. Exploratory Data Analysis

The EDA section includes:

- Sentiment class distribution
- Tweet character count and word count analysis
- Top tokens/unigrams
- Frequent hashtags
- Frequent mentions
- Sentiment distribution by day of the week
- Top users and their sentiment share
- Polarity and subjectivity analysis using TextBlob

### 4. Feature Engineering

The project uses TF-IDF vectorization through a PySpark ML pipeline:

- `RegexTokenizer`
- `StopWordsRemover`
- `HashingTF`
- `IDF`

### 5. Model Building

A Multinomial Naive Bayes classifier is trained using Spark MLlib.

The model pipeline includes:

```text
Text cleaning → Tokenization → Stopword removal → HashingTF → IDF → Naive Bayes classifier
```

### 6. Model Evaluation

The dataset is split into training and testing sets using an 80:20 split.

| Metric | Value |
|---|---:|
| Accuracy | 0.7440 |

## Key Results

- The dataset contains 1,600,000 tweets.
- The sentiment classes are balanced, with 800,000 negative and 800,000 positive tweets.
- No missing values were found in the original dataset.
- The Naive Bayes model achieved an accuracy of approximately **74.40%**.
- Tweet length showed very weak correlation with sentiment, with a correlation value of approximately **-0.0373**.

## How to Run the Project

### Option 1: Run in Databricks

1. Create a Databricks workspace or cluster.
2. Upload the dataset to DBFS/FileStore.
3. Upload the notebook from the `notebooks/` folder.
4. Update the dataset path if needed:

```python
df = spark.read.option("header", False).option("inferSchema", True).csv("dbfs:/FileStore/training_1600000_processed_noemoticon.csv")
```

5. Run the notebook cells from top to bottom.

### Option 2: Run Locally with PySpark

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Place the dataset in:

```text
data/raw/training_1600000_processed_noemoticon.csv
```

3. Update the input path in the notebook to:

```python
df = spark.read.option("header", False).option("inferSchema", True).csv("data/raw/training_1600000_processed_noemoticon.csv")
```

4. Run the notebook using Jupyter or VS Code.

## Input Files to Upload

The following files are required for the repository:

| File | Purpose | Upload to GitHub? |
|---|---|---|
| `notebooks/Big Data Project - Sentiment Analysis.ipynb` | Main project notebook | Yes |
| `data/raw/README.md` | Explains how to get the raw dataset | Yes |
| `data/raw/sample_input_schema.csv` | Shows expected raw dataset structure | Yes |
| `data/processed/cleaned_output_schema.csv` | Shows expected cleaned output format | Yes |
| `requirements.txt` | Python package dependencies | Yes |
| `.gitignore` | Prevents large/raw files from being committed | Yes |

Do not upload the full raw dataset unless GitHub file size limits and dataset licensing allow it.

## Output Files to Upload

The following output files are useful to include:

| File | Purpose |
|---|---|
| `outputs/model_results.md` | Summary of model results and project findings |
| `outputs/metrics.json` | Machine-readable model metrics |
| `data/processed/cleaned_output_schema.csv` | Sample schema of the cleaned dataset |

## Future Improvements

- Compare Naive Bayes with Logistic Regression, Random Forest, and Linear SVM.
- Add confusion matrix, precision, recall, and F1-score.
- Save the trained Spark ML pipeline model.
- Add hyperparameter tuning using cross-validation.
- Improve preprocessing using bigram and trigram features.
- Deploy the model as a simple prediction API.

## Author

**Thinesh Kumar Deivanai**  
Data Analyst | Business Intelligence & Strategy Analytics
