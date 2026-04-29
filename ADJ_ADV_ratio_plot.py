"""Script to plot the adjective-adverb ratio per chunk from adjective-adverb ratio CSV file."""
import pandas as pd
import matplotlib.pyplot as plt
import argparse


def plot_adj_adv_ratio(input_csv, output_image):
    # Read the CSV into a DataFrame
    df = pd.read_csv(input_csv)

    y_min, y_max = 0, 2.00

    # Plot the data on a bar plot
    plt.figure(figsize=(10, 6))
    plt.bar(df.index, df['Adj_Adv_Ratio'], color='green')
    plt.xticks(rotation=90)  # Rotate the x labels to show them more clearly
    plt.xlabel('Chunks of Text')
    plt.ylabel('Adjective-Adverb Ratio')
    plt.title('Adjective to Adverb Ratios Across Different Texts')
    plt.ylim(y_min, y_max)  # Set the y-axis limits
    plt.tight_layout()  # Adjust the layout to fit everything nicely

    # Save the plot to the specified output path
    plt.savefig(output_image)
    plt.close()


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Plot Adjective/Adverb ratio from a CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file containing Adjective/Adverb ratio data.")
    parser.add_argument("output_image", type=str, help="The output path for the image file.")

    args = parser.parse_args()

    plot_adj_adv_ratio(args.input_csv, args.output_image)


if __name__ == "__main__":
    main()
