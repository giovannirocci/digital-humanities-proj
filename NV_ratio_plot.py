"""Script to plot NV ratio per chunk from noun-verb ratio CSV file."""
import pandas as pd
import matplotlib.pyplot as plt
import argparse


def plot_nv_ratio(input_csv, output_image):
    # Read the CSV into a DataFrame
    df = pd.read_csv(input_csv)

    y_min, y_max = 0, 2.65

    # Create a bar plot of the NV ratio
    plt.figure(figsize=(10, 6))
    plt.bar(df.index, df['NV Ratio'], color='skyblue')
    plt.xticks(rotation=90)  # Rotate the x labels to show them more clearly
    plt.xlabel('Chunks of Text')
    plt.ylabel('Verb-Noun Ratio')
    plt.title('Verb to Noun Ratios Across Different Texts')
    plt.ylim(y_min, y_max)  # Set the y-axis limits to be the same for all plots
    plt.tight_layout()  # Adjust the layout to fit everything nicely

    # Save the plot to the specified output path
    plt.savefig(output_image)
    plt.close()


def main():
    # Parse command-line arguments
    parser = argparse.ArgumentParser(description="Plot NV ratio from a CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file containing NV ratio data.")
    parser.add_argument("output_image", type=str, help="The output path for the image file.")

    args = parser.parse_args()

    plot_nv_ratio(args.input_csv, args.output_image)


if __name__ == "__main__":
    main()
