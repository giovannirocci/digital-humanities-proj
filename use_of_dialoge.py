"""Script to calculate the frequency of interjections and pronouns from a CSV file containing POS tags counts."""
import pandas as pd
import argparse


def calculate_dialogue_features(input_csv, output_interjections_csv, output_pronouns_csv):
    # Load the POS tag data
    df = pd.read_csv(input_csv)

    # Calculate the sum of all dialogue-related tags
    df['Interjections'] = df['UH']
    df['Pronouns'] = df[['PRP', 'PRP$']].sum(axis=1)

    # Calculate total words
    df['Total_Words'] = df.drop('Filename', axis=1).sum(axis=1)

    # Calculate frequency (as a percentage of total words)
    df['Interjection_Freq'] = (df['Interjections'] / df['Total_Words']) * 100
    df['Pronoun_Freq'] = (df['Pronouns'] / df['Total_Words']) * 100

    # Prepare DataFrames for output
    output_interjections = df[['Filename', 'Interjections', 'Interjection_Freq']]
    output_pronouns = df[['Filename', 'Pronouns', 'Pronoun_Freq']]

    # Write to new CSV files
    output_interjections.to_csv(output_interjections_csv, index=False)
    output_pronouns.to_csv(output_pronouns_csv, index=False)
    print(f"Interjection data saved to {output_interjections_csv}")
    print(f"Pronoun data saved to {output_pronouns_csv}")


def main():
    # Parse command line arguments
    parser = argparse.ArgumentParser(description="Calculate dialogue-related POS frequencies.")
    parser.add_argument("input_csv", type=str, help="Input CSV file with POS counts.")
    parser.add_argument("output_interjections_csv", type=str, help="Output CSV file for interjection results.")
    parser.add_argument("output_pronouns_csv", type=str, help="Output CSV file for pronoun results.")

    args = parser.parse_args()

    calculate_dialogue_features(args.input_csv, args.output_interjections_csv, args.output_pronouns_csv)


if __name__ == "__main__":
    main()
