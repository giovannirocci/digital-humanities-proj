import pandas as pd
from scipy import stats
import os

# Define the path to the folders containing the CSV files for each author
path_dickens = "path_to_Dickens_csv_folder"
path_twain = "path_to_Twain_csv_folder"

# List of metrics to test
metrics = ['D_ADJ_ADV_ratio.csv', 'D_AN_ratio.csv', 'D_avg_sen_len.csv',
           'D_lex_div.csv', 'D_NV_ratio.csv', 'D_use_of_dialoge.csv']

# Function to perform t-test
def perform_t_tests(metric):
    # Load the datasets
    data_dickens = pd.read_csv(os.path.join(path_dickens, metric))
    data_twain = pd.read_csv(os.path.join(path_twain, metric.replace("D_", "T_")))  # assuming Twain's metrics start with 'T_'

    # Calculate the t-test on TWO RELATED samples of scores
    t_stat, p_value = stats.ttest_ind(data_dickens.iloc[:, 1], data_twain.iloc[:, 1])  # assuming the relevant metric is in the second column

    print(f"Results for {metric}:")
    print(f"T-statistic: {t_stat}")
    print(f"P-value: {p_value}\n")

# Run t-tests for each metric
for metric in metrics:
    perform_t_tests(metric)
