import pandas as pd
import os
import argparse


def merge_csv_files(directory):
    # Initialize an empty DataFrame
    merged_df = pd.DataFrame()

    for filename in os.listdir(directory):
        if filename.endswith(".csv"):
            file_path = os.path.join(directory, filename)
            # Read the CSV file into a DataFrame
            df = pd.read_csv(file_path)
            # If the merged DataFrame is empty, assign the current DataFrame to it
            if merged_df.empty:
                merged_df = df
            else:
                # Otherwise, merge the DataFrames on the filename column
                merged_df = pd.merge(merged_df, df, on='Filename')

    if "Dickens" in directory:
        merged_df["Author"] = "Dickens"
    elif "Twain" in directory:
        merged_df["Author"] = "Twain"

    return merged_df


def get_author_from_filename(filename):
    if "Life_on_the_Mississippi" in filename:
        return "Twain"
    elif "The_mystery_of_Edwin_Drood" in filename:
        return "Dickens"
    else:
        return ""


def main():
    parser = argparse.ArgumentParser(description="Merge CSV files from given directories.")
    parser.add_argument("-d1", "--directory1", type=str, help="The first directory containing CSV files.")
    parser.add_argument("-d2", "--directory2", required= False, type=str, help="The second directory containing CSV files.")
    parser.add_argument("-o", "--output_file", type=str, help="The file to write the merged CSV.")
    parser.add_argument("-test",required= False, type= bool, help="Test the function with only one directory.")
    args = parser.parse_args()

    df_1 = merge_csv_files(args.directory1)
    if not args.test:
        df_2 = merge_csv_files(args.directory2)
        final_df = pd.concat([df_1, df_2], axis=0, ignore_index=True)
    else:
        final_df = df_1
        final_df["Actual Author"] = final_df["Filename"].apply(get_author_from_filename)

    final_df = final_df.drop(columns=["Interjections", "Total Nouns", "Total Verbs", "Pronouns"])
    final_df.to_csv(args.output_file, index=False)


if __name__ == "__main__":
    main()