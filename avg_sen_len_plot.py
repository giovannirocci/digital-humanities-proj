"""Script to plot the average sentence length per chunk from CSV file."""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import argparse


def plot_avg_sentence_length(input_csv, output_image):
    # Read the data from the CSV file
    df = pd.read_csv(input_csv)

    y_min, y_max = 0, 35

    # Use Seaborn to create a scatter plot
    plt.figure(figsize=(10, 8))
    plot = sns.scatterplot(x=df.index, y="Average Word Count per Sentence", data=df)

    plot.set_title('Average Sentence Length per Chunk')  # Add a title
    plt.tight_layout()  # Fit the plot neatly
    plt.xlabel('Number of Chunks')

    # Set the y-axis limits
    plt.ylim(y_min, y_max)

    # Save the plot to a file
    plt.savefig(output_image)

    # Show the plot
    plt.show()


def main():
    # Initialize argument parser
    parser = argparse.ArgumentParser(description="Plot average sentence length from a CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file with the data.")
    parser.add_argument("output_image", type=str, help="The filename for the output graph image.")

    # Parse the arguments
    args = parser.parse_args()

    # Generate the plot
    plot_avg_sentence_length(args.input_csv, args.output_image)


if __name__ == "__main__":
    main()
