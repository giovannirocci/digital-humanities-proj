import argparse
import pandas as pd
import matplotlib.pyplot as plt


def parse_args():
    parser = argparse.ArgumentParser(description="Plot the top words with highest TF-IDF scores from a CSV file.")
    parser.add_argument("csv_file", help="Input CSV file containing TF-IDF scores")
    parser.add_argument("--top-n", "-n", type=int, default=10, help="Number of top words to plot (default: 10)")
    parser.add_argument("--output", "-o", default="top_words_tfidf.png",
                        help="Output PNG file (default: top_words_tfidf.png)")
    return parser.parse_args()


def main():
    args = parse_args()

    # Read TF-IDF scores from the CSV file
    df = pd.read_csv(args.csv_file)

    # Sort words by TF-IDF score in descending order
    df_sorted = df.sort_values(by="Aggregated TF-IDF Score", ascending=False)

    # Select the top N words with highest TF-IDF scores
    top_n_words = df_sorted.head(args.top_n)
    top_n_words = top_n_words.iloc[::-1]

    # Create a bar plot
    plt.figure(figsize=(10, 6))
    plt.barh(range(len(top_n_words)), top_n_words["Aggregated TF-IDF Score"], align="center")
    plt.yticks(range(len(top_n_words)), top_n_words["Word"])
    plt.xlabel("TF-IDF Score")
    plt.ylabel("Word")
    plt.title(f"Top {args.top_n} Words with Highest TF-IDF Scores")

    plt.savefig(args.output)
    plt.show()


if __name__ == "__main__":
    main()
