"""Script to calculate the ratio of adjectives to adverbs from a CSV file containing POS tag counts."""
import pandas as pd
import argparse


def calculate_adj_adv_ratio(input_csv, output_csv):
    # Load the POS tag data into a DataFrame
    df = pd.read_csv(input_csv)

    # Calculate the sum of adjectives and adverbs
    df['Adjectives'] = df['JJ'] + df['JJR'] + df['JJS']
    df['Adverbs'] = df['RB'] + df['RBR'] + df['RBS']

    # Calculate the ratio of adjectives to adverbs
    # We add a small number to avoid division by zero
    df['Adj_Adv_Ratio'] = df['Adjectives'] / (df['Adverbs'] + 0.001)

    # Select only relevant columns
    df_output = df[['Filename', 'Adj_Adv_Ratio']]

    # Write to CSV file
    df_output.to_csv(output_csv, index=False)
    print(f"Adjective to adverb ratios written to {output_csv}")


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Calculate the ratio of adjectives to adverbs in a CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file with POS tag counts.")
    parser.add_argument("output_csv", type=str, help="The CSV file to save the adjective to adverb ratios.")

    args = parser.parse_args()

    calculate_adj_adv_ratio(args.input_csv, args.output_csv)


if __name__ == "__main__":
    main()
