import os
import string
import pandas as pd
import argparse


def read_text_files(directory):
    texts = []
    for filename in os.listdir(directory):
        if filename.endswith(".txt"):
            with open(os.path.join(directory, filename), 'r', encoding='utf-8') as file:
                texts.append(file.read())
    return texts


def count_punctuation(text, punctuation_marks):
    counts = {mark: text.count(mark) for mark in punctuation_marks}
    total_words = len(text.split())
    normalized_counts = {mark: count / total_words for mark, count in counts.items()}
    return normalized_counts


def extract_punctuation_usage(texts, punctuation_marks):
    punctuation_data = []
    for i, text in enumerate(texts):
        counts = count_punctuation(text, punctuation_marks)
        counts['filename'] = f'text_chunk_{i + 1}'
        punctuation_data.append(counts)
    return pd.DataFrame(punctuation_data)


def save_to_csv(df, output_file):
    df.to_csv(output_file, index=False)


def main(dickens_dir, twain_dir, output_file):
    punctuation_marks = list(string.punctuation)

    dickens_texts = read_text_files(dickens_dir)
    twain_texts = read_text_files(twain_dir)

    dickens_df = extract_punctuation_usage(dickens_texts, punctuation_marks)
    twain_df = extract_punctuation_usage(twain_texts, punctuation_marks)

    # Add an author column
    dickens_df['author'] = 'Dickens'
    twain_df['author'] = 'Twain'

    # Concatenate both dataframes
    combined_df = pd.concat([dickens_df, twain_df], ignore_index=True)

    # Save to CSV
    save_to_csv(combined_df, output_file)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Extract punctuation usage from text files and save to CSV.')
    parser.add_argument('-d', '--dickens_dir', type=str, help='Path to the directory containing Dickens\' text files.')
    parser.add_argument('-t', '--twain_dir', type=str, help='Path to the directory containing Twain\' text files.')
    parser.add_argument('-o', '--output_file', type=str, help='Path to the output CSV file.')

    args = parser.parse_args()

    main(args.dickens_dir, args.twain_dir, args.output_file)
