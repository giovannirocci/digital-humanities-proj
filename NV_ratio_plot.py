import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import argparse


def plot_nv_ratio(input_csv, output_image):
    # Read the CSV into a DataFrame
    df = pd.read_csv(input_csv)

    # Create the plot using seaborn
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(14, 10))
    sns.barplot(x="Filename", y="NV Ratio", data=df, palette="viridis")

    # Rotate x-labels for better readability
    plt.xticks(rotation=90)

    # Add labels and title
    plt.xlabel('File')
    plt.ylabel('Noun-Verb Ratio')
    plt.title('Noun-Verb Ratio across Texts')

    # Save the plot
    plt.savefig(output_image, bbox_inches='tight')
    plt.close()  # Close the figure to free memory


def main():
    parser = argparse.ArgumentParser(description="Plot NV ratio from a CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file containing NV ratio data.")
    parser.add_argument("output_image", type=str, help="The output path for the image file.")

    args = parser.parse_args()

    plot_nv_ratio(args.input_csv, args.output_image)


if __name__ == "__main__":
    main()
