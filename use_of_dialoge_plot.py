"""Script to plot the frequency of interjections per chunk from pronouns and interjection frequency CSV files."""
import pandas as pd
import matplotlib.pyplot as plt
import argparse


def plot_dialogue_features(input_interjections_csv, input_pronouns_csv, output_dir):
    # Load the CSV files for interjections and pronouns
    df_interjections = pd.read_csv(input_interjections_csv)
    df_pronouns = pd.read_csv(input_pronouns_csv)

    y_max_interjections = 0.40
    y_max_pronouns = 14.5

    # Plot for Interjection Frequency
    plt.figure(figsize=(14, 10))
    plt.bar(df_interjections.index, df_interjections['Interjection_Freq'], color='skyblue')
    plt.xlabel('Chunks of Text')
    plt.ylabel('Interjection Frequency')
    plt.title('Interjection Frequency across Texts')
    plt.ylim(0, y_max_interjections)
    plt.savefig(f"{output_dir}/interjection_freq_plot.png", bbox_inches='tight')
    plt.clf()  # Clear the current figure

    # Plot for Pronoun Frequency
    plt.figure(figsize=(14, 10))
    plt.bar(df_pronouns.index, df_pronouns['Pronoun_Freq'], color='lightcoral')
    plt.xticks(rotation=90)
    plt.xlabel('Chunks of Text')
    plt.ylabel('Pronoun Frequency')
    plt.title('Pronoun Frequency across Texts')
    plt.ylim(0, y_max_pronouns)
    plt.savefig(f"{output_dir}/pronoun_freq_plot.png", bbox_inches='tight')
    plt.close('all')  # Close all figures


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Plot dialogue feature frequencies from CSV files.")
    parser.add_argument("input_interjections_csv", type=str, help="Input CSV file with interjection data.")
    parser.add_argument("input_pronouns_csv", type=str, help="Input CSV file with pronoun data.")
    parser.add_argument("output_dir", type=str, help="The directory to save the plot images.")

    args = parser.parse_args()

    plot_dialogue_features(args.input_interjections_csv, args.input_pronouns_csv, args.output_dir)


if __name__ == "__main__":
    main()
