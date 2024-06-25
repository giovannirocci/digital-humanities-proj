"""Script to perform a one-sided t-test on features that turned out to be different in the two-sided t-test."""
import pandas as pd
from scipy import stats
import argparse


def perform_one_sided_t_test(input_csv_1, input_csv_2, metric_name, tail_direction, output):
    # Load the datasets, one for each group (Dickens vs. Twain)
    data_1 = pd.read_csv(input_csv_1)
    data_2 = pd.read_csv(input_csv_2)

    # Calculate the t-test on two independent samples for the given feature
    t_stat, p_value_two_tailed = stats.ttest_ind(data_1[metric_name], data_2[metric_name], equal_var=False)

    # Determine the one-tailed p-value
    if tail_direction == 'greater':
        p_value_one_tailed = p_value_two_tailed / 2 if t_stat > 0 else 1 - p_value_two_tailed / 2
        direction = 'higher'
    else:
        p_value_one_tailed = p_value_two_tailed / 2 if t_stat < 0 else 1 - p_value_two_tailed / 2
        direction = 'lower'

    # Check if the one-sided test is significant
    significant = p_value_one_tailed < 0.05

    # Write the results to a report .txt output file
    with open(output, 'w', encoding='utf-8') as f:
        f.write(f"Results for {metric_name} (one-sided, testing if group 1 is {tail_direction}):\n")
        f.write(f"T-statistic: {t_stat}\n")
        f.write(f"P-value (one-tailed): {p_value_one_tailed}\n")
        f.write(f"Group 1 has significantly {direction} {metric_name} than Group 2: {'Yes' if significant else 'No'}\n")


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Perform one-sided t-tests on selected metrics.")
    parser.add_argument("input_csv_1", type=str, help="Input CSV file for group 1.")
    parser.add_argument("input_csv_2", type=str, help="Input CSV file for group 2.")
    parser.add_argument("metric_name", type=str, help="Name of the metric (feature) in the CSV files for t-test.")
    parser.add_argument("tail_direction", type=str, choices=['greater', 'less'],
                        help="Direction for one-sided t-test ('greater' if group 1 expected to be higher).")
    parser.add_argument("output_file", type=str, help="Output txt file for the results")

    args = parser.parse_args()

    perform_one_sided_t_test(args.input_csv_1, args.input_csv_2, args.metric_name, args.tail_direction,
                             args.output_file)


if __name__ == "__main__":
    main()
