"""Script to calculate the Noun-Verb ratio from a CSV file containing POS tag counts."""
import pandas as pd
import argparse


def calculate_nv_ratios(input_csv, output_csv):
    # Read the POS tag counts from the CSV
    df = pd.read_csv(input_csv)

    # Define POS tags for nouns and verbs
    noun_tags = ['NN', 'NNS', 'NNP', 'NNPS']
    verb_tags = ['VB', 'VBD', 'VBG', 'VBN', 'VBP', 'VBZ']

    # Check for the necessary columns and calculate the NV ratio
    if all(tag in df.columns for tag in noun_tags + verb_tags):
        # Sum up the counts of all noun and verb tags
        df['Total Nouns'] = df[noun_tags].sum(axis=1)
        df['Total Verbs'] = df[verb_tags].sum(axis=1)

        # Calculate NV Ratio, handling division by zero
        df['NV Ratio'] = df['Total Nouns'] / df['Total Verbs']
        df['NV Ratio'].fillna(0, inplace=True)  # Replace any NaN results with 0

        # Select relevant columns to save to new CSV
        df_output = df[['Filename', 'Total Nouns', 'Total Verbs', 'NV Ratio']]
        df_output.to_csv(output_csv, index=False)
        print(f"NV ratios calculated and saved to {output_csv}")
    else:
        print("Error: Not all necessary POS tags are present in the CSV.")


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Calculate NV ratios from a CSV file of POS tag counts.")
    parser.add_argument("input_csv", type=str, help="Input CSV file with POS tag counts.")
    parser.add_argument("output_csv", type=str, help="Output CSV file to save NV ratios.")

    args = parser.parse_args()
    calculate_nv_ratios(args.input_csv, args.output_csv)


if __name__ == "__main__":
    main()
