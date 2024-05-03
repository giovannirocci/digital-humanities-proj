import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import argparse

def plot_dialogue_features(input_interjections_csv, input_pronouns_csv, output_dir):
    # Load the CSV files for interjections and pronouns
    df_interjections = pd.read_csv(input_interjections_csv)
    df_pronouns = pd.read_csv(input_pronouns_csv)

    # Plot for Interjection Frequency
    plt.figure(figsize=(14, 10))
    sns.barplot(x="Filename", y="Interjection_Freq", data=df_interjections, palette="viridis")
    plt.xticks(rotation=90)
    plt.xlabel('File')
    plt.ylabel('Interjection Frequency')
    plt.title('Interjection Frequency across Texts')
    plt.savefig(f"{output_dir}/interjection_freq_plot.png", bbox_inches='tight')
    plt.clf()  # Clear the current figure

    # Plot for Pronoun Frequency
    plt.figure(figsize=(14, 10))
    sns.barplot(x="Filename", y="Pronoun_Freq", data=df_pronouns, palette="magma")
    plt.xticks(rotation=90)
    plt.xlabel('File')
    plt.ylabel('Pronoun Frequency')
    plt.title('Pronoun Frequency across Texts')
    plt.savefig(f"{output_dir}/pronoun_freq_plot.png", bbox_inches='tight')
    plt.close('all')  # Close all figures

def main():
    parser = argparse.ArgumentParser(description="Plot dialogue feature frequencies from CSV files.")
    parser.add_argument("input_interjections_csv", type=str, help="Input CSV file with interjection data.")
    parser.add_argument("input_pronouns_csv", type=str, help="Input CSV file with pronoun data.")
    parser.add_argument("output_dir", type=str, help="The directory to save the plot images.")

    args = parser.parse_args()

    plot_dialogue_features(args.input_interjections_csv, args.input_pronouns_csv, args.output_dir)

if __name__ == "__main__":
    main()
