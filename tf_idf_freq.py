import argparse
import os
import csv
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
import spacy


def parse_args():
    parser = argparse.ArgumentParser(description="Calculate TF-IDF scores for words in a corpus and aggregate the "
                                                 "scores.")
    parser.add_argument("--input_directory", "-i", type=str, help="Path to directory containing text files")
    parser.add_argument("--output", "-o", type=str, help="Output filepath in csv format")
    return parser.parse_args()


def read_files(directory_path):
    corpus = []
    for filename in os.listdir(directory_path):
        filepath = os.path.join(directory_path, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            corpus.append(f.read())
    return corpus


def remove_named_entities(texts):
    nlp = spacy.load("en_core_web_sm")
    filtered_texts = []
    for text in texts:
        doc = nlp(text)
        filtered_text = " ".join(token.text for token in doc if not token.ent_type_)
        filtered_texts.append(filtered_text)
    return filtered_texts


def save_to_csv(word_tfidf_scores, output_file):
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Word", "Aggregated TF-IDF Score"])
        for word, score in word_tfidf_scores.items():
            writer.writerow([word, score])


def main():
    args = parse_args()
    corpus = read_files(args.input_directory)

    filtered_corpus = remove_named_entities(corpus)

    # Initialize TF-IDF vectorizer
    tfidf_vectorizer = TfidfVectorizer(stop_words='english')

    # Compute TF-IDF scores for the corpus
    tfidf_matrix = tfidf_vectorizer.fit_transform(filtered_corpus)

    # Get the feature names (words) from the vectorizer
    feature_names = tfidf_vectorizer.get_feature_names_out()

    # Create a dictionary to store aggregated TF-IDF scores for each word
    word_tfidf_scores = {}

    # Iterate over each word and aggregate TF-IDF scores
    for i, word in enumerate(feature_names):
        # Get TF-IDF scores for the current word across all documents
        tfidf_scores = tfidf_matrix[:, i].toarray().flatten()
        # Aggregate TF-IDF scores
        aggregated_tfidf_score = np.sum(tfidf_scores)
        # Store the aggregated TF-IDF score for the word in the dictionary
        word_tfidf_scores[word] = aggregated_tfidf_score

    # Sort words by aggregated TF-IDF score in descending order
    sorted_word_tfidf_scores = sorted(word_tfidf_scores.items(), key=lambda x: x[1], reverse=True)

    if args.output:
        save_to_csv(word_tfidf_scores, args.output)


if __name__ == "__main__":
    main()
