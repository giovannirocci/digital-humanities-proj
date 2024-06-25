"""Script to perform two-sided t-tests on the metrics extracted from the novels of Charles Dickens and Mark Twain."""
import pandas as pd
from scipy import stats
import os

# Paths to the datasets
path_dickens = "stats/Dickens/csv"
path_twain = "stats/Twain/csv"

# List of metrics to test
metrics = ['ADJ_ADV_ratio.csv', 'AN_ratio.csv', 'avg_sen_len.csv',
           'lex_div.csv', 'NV_ratio.csv', 'interj.csv', 'pronouns.csv', 'comma.csv', 'exclamationmark.csv',
           'questionmark.csv', 'doublequote.csv', 'singlequote.csv']

# Output file
out = "2_sided_report.txt"


# Function to perform t-test
def perform_t_tests(metric):
    res = []
    # Load the datasets
    data_dickens = pd.read_csv(os.path.join(path_dickens, "D_" + metric))
    data_twain = pd.read_csv(os.path.join(path_twain, "T_" + metric))

    res.append(f"H0: there is no significant difference between Dickens' and Twain's {metric.rstrip('.csv')}")
    res.append(f"H1: there is a significant difference between Dickens' and Twain's {metric.rstrip('.csv')}")

    alpha = 0.05
    # Calculate the t-test on two independent samples of scores, i.e. the extracted features for Dickens and Twain
    t_stat, p_value = stats.ttest_ind(data_dickens.iloc[:, 1], data_twain.iloc[:, 1])

    res.append(f"Results for {metric}:")
    res.append(f"T-statistic: {t_stat}")
    res.append(f"P-value: {p_value}")

    # Compare the p-value to the significance level
    if p_value <= alpha:
        res.append("Reject H0: There is a significant difference between the samples.")
    else:
        res.append("Fail to reject H0: There is no significant difference between the samples.")
    res.append("-"*50)

    return res


results_nested = []
# Run t-tests for each metric
for metric in metrics:
    partial = perform_t_tests(metric)
    results_nested.append(partial)

# Flatten the nested list of results
result_flat = [x for xs in results_nested for x in xs]

# Write the results to a report file
with open(out, 'w', encoding='utf-8') as f:
    for elem in result_flat:
        f.write(elem + "\n")
