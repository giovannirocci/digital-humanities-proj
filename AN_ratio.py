import pandas as pd
import matplotlib.pyplot as plt
import argparse

def plot_an_ratio(input_csv, output_image):
    df = pd.read_csv(input_csv)
    df['AN_ratio'] = df[['JJ', 'JJR', 'JJS']].sum(axis=1) / df[['NN', 'NNS', 'NNP', 'NNPS']].sum(axis=1)
    plt.figure(figsize=(10, 5))
    plt.bar(df['Filename'], df['AN_ratio'], color='blue')
    plt.xlabel('Filename')
    plt.ylabel('Adjective-Noun Ratio')
    plt.title('Adjective to Noun Ratio per Text')
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig(output_image)
    plt.show()

def main():
    parser = argparse.ArgumentParser(description="Plot Adjective-Noun ratio from CSV file.")
    parser.add_argument("input_csv", type=str, help="The CSV file containing POS tag counts.")
    parser.add_argument("output_image", type=str, help="The output image file for the plot.")
    args = parser.parse_args()
    plot_an_ratio(args.input_csv, args.output_image)

if __name__ == "__main__":
    main()
