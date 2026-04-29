"""Script to calculate the Adjective-Noun ratio from a CSV file containing POS tag counts."""
import pandas as pd
import argparse


def save_an_ratio(input_csv, output_csv):
    # Read the CSV file
    df = pd.read_csv(input_csv)
    # Compute the Adjective-Noun ratio (number of adjectives divided by number of nouns)
    df['AN_ratio'] = df[['JJ', 'JJR', 'JJS']].sum(axis=1) / df[['NN', 'NNS', 'NNP', 'NNPS']].sum(axis=1)
    # Select only the Filename and AN_ratio columns
    output_df = df[['Filename', 'AN_ratio']]
    # Save the result to a new CSV file
    output_df.to_csv(output_csv, index=False)


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Calculate and save Adjective-Noun ratio from CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file containing POS tag counts.")
    parser.add_argument("output_csv", type=str, help="The output CSV file to save the computed ratios.")
    args = parser.parse_args()
    save_an_ratio(args.input_csv, args.output_csv)


if __name__ == "__main__":
    main()
