import pandas as pd
import argparse


def calculate_dialogue_features(input_csv, output_csv):
    # Load the POS tag data
    df = pd.read_csv(input_csv)

    # Calculate the sum of all dialogue-related tags
    df['Interjections'] = df['UH']
    df['Pronouns'] = df[['PRP', 'PRP$']].sum(axis=1)

    # Calculate total words (assuming the sum of all POS tags represents this)
    df['Total_Words'] = df.drop('Filename', axis=1).sum(axis=1)

    # Calculate frequency (as a percentage of total words)
    df['Interjection_Freq'] = (df['Interjections'] / df['Total_Words']) * 100
    df['Pronoun_Freq'] = (df['Pronouns'] / df['Total_Words']) * 100

    # Select columns to output
    output_df = df[['Filename', 'Interjections', 'Interjection_Freq', 'Pronouns', 'Pronoun_Freq']]

    # Write to new CSV
    output_df.to_csv(output_csv, index=False)
    print(f"Output saved to {output_csv}")


def main():
    parser = argparse.ArgumentParser(description="Calculate dialogue-related POS frequencies.")
    parser.add_argument("input_csv", type=str, help="Input CSV file with POS counts.")
    parser.add_argument("output_csv", type=str, help="Output CSV file to save the results.")

    args = parser.parse_args()

    calculate_dialogue_features(args.input_csv, args.output_csv)


if __name__ == "__main__":
    main()
