# Digital Humanities Course Project:
## Comparative Analysis of writing Styles and Authorship Attribution of Charles Dickens and Mark Twain

### Authors:

- Giovanni Rocci (22-729-156)
- Siro Rosenau (22-711-804)

### Project Description:

This project aims to compare the writing styles of Charles Dickens and Mark Twain, two of the most famous authors of the 19th century. We use NLP techniques to analyze the writing styles of the two authors and compare them. We also use machine learning techniques to perform authorship attribution, i.e., to determine the author of a text based on its writing style. We use the extracted stylisitc features from works of Charles Dickens and Mark Twain as training data and test the model on other texts written by the two authors. The project involves the following steps:
1. Data Collection (manual)
2. Data Preprocessing
3. Feature Extraction
4. Exploratory Data Analysis
5. Machine Learning Model

### Usage:
Note: The sequent steps have been executed in the order they are listed.

Note: Books have been previously downloaded as plain text files and saved in the `raw_data` folder.

`preprocess.py`: 
- This script preprocesses the books in `raw_data` folder and saves the output in `clean_data` folder.

`avg_sen_len.py` & `avg_sen_len_plot.py`:
- These scripts calculate the average sentence length of each chunk saved in `clean_data`, save the data to `stats/Author/csv` folder and the plotting to `stats/Author/plots`.

`lex_div.py` & `lex_div_plot.py`:
- These scripts calculate the lexical diversity of each chunk saved in `clean_data`, save the data to `stats/Author/csv` folder and the plotting to `stats/Author/plots`.

`punctuation.py` & `punct_plot.py`:
- These scripts calculate the frequency of selected punctuation marks for each chunk saved in `clean_data`, save the data to `stats/Author/csv` folder and the plotting to `stats/Author/plots`.

`POS.py`:
- This script extracts the POS tags frequencies for each chunk saved in `clean_data` and saves the output to `POS.csv` in `stats/Author/csv`.

`ADJ_ADV_ratio.py` & `ADJ_ADV_ratio_plot.py`:
- These scripts calculate the adjective adverb ratio from `POS.csv`, save the data to `stats/Author/csv` folder and the plotting to `stats/Author/plots`.

`AN_ratio.py` & `AN_ratio_plot.py`:
- These scripts calculate the adjective noun ratio from `POS.csv`, save the data to `stats/Author/csv` folder and the plotting to `stats/Author/plots`.

`NV_ratio.py` & `NV_ratio_plot.py`:
- These scripts calculate the noun verb ratio from `POS.csv`, save the data to `stats/Author/csv` folder and the plotting to `stats/Author/plots`.

`use_of_dialogue.py` & `use_of_dialogue_plot.py`:
- These scripts calculate pronouns and interjections frequencies from `POS.csv`, save the data to `stats/Author/csv` folder and the plotting to `stats/Author/plots`.

`2_sided_t_test.py`:
- This script performs a two-sided t-test on the features stored in `stats/Author/csv` from both authors and saves a .txt report file in `t-tests` folder.

`1_sided_t_test.py`:
- This script performs a one-sided t-test on the features stored in `stats/Author/csv` from both authors that resulted in a significant difference from two-sided t-test and saves a .txt report file in `t-tests` folder for each feature.

`merge_features.py`:
- This script merges all the features stored in `stats/Author/csv` into a single file `stats.csv` for both authors.

`classifier.py`:
- This script trains a classifier on the features stored in `stats.csv`, test it on `test_data/test_stats.csv` and saves the output to `predictions.csv`.

Note: Test data has undergone the same preprocessing as the training data and the features have been extracted and saved in `test_data/test_stats.csv`.

