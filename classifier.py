import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Load the training data
df = pd.read_csv('stats.csv')

# Preprocess the data
y = df['Author']
# Drop non-numeric columns
df = df.drop('Author', axis=1)
X = df.drop('Filename', axis=1)


# Scale the features through z-score normalization
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Split the data into training and validation sets
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the classifier
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# Validate the classifier
print(f'Validation accuracy: {clf.score(X_val, y_val)}')

# Load the test data
test_df = pd.read_csv('test_data/test_stats.csv')
filenames = test_df['Filename']
actual_authors = test_df['Actual Author']
# Drop non-numeric columns
test_df = test_df.drop('Filename', axis=1)
test_df = test_df.drop('Actual Author', axis=1)

# Preprocess the test data
X_test = scaler.transform(test_df)

# Predict the author of each chunk in the test data
predictions = clf.predict(X_test)

# Save the predictions to a CSV file, including the header
pred_df = pd.DataFrame(predictions, columns=['Author'])
final = pd.concat([filenames, test_df, pred_df, actual_authors], axis=1, ignore_index=True)
final.to_csv('predictions.csv', index=False, header=df.columns.append(pd.Index(['Predicted Author', 'Actual Author'])))
