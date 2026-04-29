"""Script to plot the Adjective-Noun Ratio per chunk from adjective-noun ratio CSV file."""
import pandas as pd
import matplotlib.pyplot as plt
import argparse


def plot_an_ratio(input_csv, output_path):
    # Load the data into a pandas DataFrame
    df = pd.read_csv(input_csv)

    y_min, y_max = 0, 0.45

    # Plot the data on a bar plot
    plt.figure(figsize=(10, 6))
    plt.bar(df.index, df['AN_ratio'], color='skyblue')
    plt.xticks(rotation=90)  # Rotate the x labels to show them more clearly
    plt.xlabel('Chunks of Texts')
    plt.ylabel('Adjective-Noun Ratio')
    plt.title('Adjective to Noun Ratios Across Different Texts')
    plt.ylim(y_min, y_max)  # Set the y-axis limits to show the data more clearly
    plt.tight_layout()  # Adjust the layout to fit everything nicely

    # Save the plot to the specified output path
    plt.savefig(output_path)
    plt.close()


def main():
    parser = argparse.ArgumentParser(description="Plot and save the Adjective-Noun Ratio graph.")
    parser.add_argument("input_csv", type=str, help="The input CSV file with the ratios.")
    parser.add_argument("output_path", type=str, help="The output path to save the plot.")

    args = parser.parse_args()

    plot_an_ratio(args.input_csv, args.output_path)


if __name__ == "__main__":
    main()
