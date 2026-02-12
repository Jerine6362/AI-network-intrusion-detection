import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score
)
from imblearn.combine import SMOTETomek

print("Loading datasets...")

train = pd.read_csv("data/processed/train.csv")
test = pd.read_csv("data/processed/test.csv")

# Remove leakage columns
for col in ["id", "attack_cat"]:
    if col in train.columns:
        train.drop(columns=col, inplace=True)
    if col in test.columns:
        test.drop(columns=col, inplace=True)

# Encode categorical columns consistently
combined = pd.concat([train, test], ignore_index=True)

for col in combined.select_dtypes(include="object").columns:
    combined[col] = LabelEncoder().fit_transform(combined[col])

train = combined.iloc[:len(train)]
test = combined.iloc[len(train):]

# Split features/labels
selected_features = [
    "packet_len",
    "proto",
    "src_port",
    "dst_port"
]

X_train = train[selected_features]
X_test = test[selected_features]
y_train = train["label"]

X_test = test.drop("label", axis=1)
y_test = test["label"]

print("\nOriginal class distribution:")
print(y_train.value_counts())

# Feature scaling improves tree splits slightly
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Better balancing than plain SMOTE
print("\nApplying SMOTE + Tomek Links...")
balance = SMOTETomek(random_state=42)
X_train, y_train = balance.fit_resample(X_train, y_train)

print("\nBalanced distribution:")
print(pd.Series(y_train).value_counts())

# Train model
print("\nTraining model...")

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=None,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced_subsample"
)

model.fit(X_train, y_train)

# Evaluate
print("\nEvaluating...")

pred = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, pred))
print("F1 Score:", f1_score(y_test, pred, average="weighted"))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, pred))

print("\nClassification Report:")
print(classification_report(y_test, pred, zero_division=0))

# Save model
joblib.dump({
    "model": model,
    "scaler": scaler
}, "models/trained_model.pkl")

print("\nModel + scaler saved.")
