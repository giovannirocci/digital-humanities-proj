import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import argparse

def plot_dialogue_features(input_csv, output_dir):
    # Read the CSV into a DataFrame
    df = pd.read_csv(input_csv)

    # Plot for Interjection Frequency
    plt.figure(figsize=(14, 10))
    sns.barplot(x="Filename", y="Interjection_Freq", data=df, palette="viridis")
    plt.xticks(rotation=90)
    plt.xlabel('File')
    plt.ylabel('Interjection Frequency')
    plt.title('Interjection Frequency across Texts')
    plt.savefig(f"{output_dir}/interjection_freq_plot.png", bbox_inches='tight')

    # Clear the figure to free up memory and avoid any overlap
    plt.clf()

    # Plot for Pronoun Frequency
    plt.figure(figsize=(14, 10))
    sns.barplot(x="Filename", y="Pronoun_Freq", data=df, palette="magma")
    plt.xticks(rotation=90)
    plt.xlabel('File')
    plt.ylabel('Pronoun Frequency')
    plt.title('Pronoun Frequency across Texts')
    plt.savefig(f"{output_dir}/pronoun_freq_plot.png", bbox_inches='tight')

    plt.close('all')  # Close all the figures to free memory

def main():
    parser = argparse.ArgumentParser(description="Plot dialogue feature frequencies from a CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file containing dialogue feature frequency data.")
    parser.add_argument("output_dir", type=str, help="The directory to save the plot images.")

    args = parser.parse_args()

    plot_dialogue_features(args.input_csv, args.output_dir)

if __name__ == "__main__":
    main()
