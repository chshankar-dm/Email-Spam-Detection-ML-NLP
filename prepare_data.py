
import pandas as pd
from DP import clean

# 1. Load original dataset
df = pd.read_csv("raw_dataset.csv")

# 2. Select required columns
df = df[["text", "label_num"]].copy()

# 3. Rename columns
df.rename(columns={
    "text": "Email",
    "label_num": "Label"
}, inplace=True)

# 4. Remove missing records
df.dropna(subset=["Email", "Label"], inplace=True)

# 5. Convert labels
df["Label"] = df["Label"].astype(int)

# 6. Clean email text using NLP
cleaned_emails = []

for message in df["Email"]:
    cleaned_message, _ = clean(str(message))
    cleaned_emails.append(cleaned_message)

df["Email"] = cleaned_emails

# 7. Remove empty emails
df = df[df["Email"].str.strip() != ""]

# 8. Save cleaned dataset
df.to_csv("Cleaned_Data.csv", index=False)

print("Dataset preparation completed!")
print("Total records:", len(df))
print("\nLabel distribution:")
print(df["Label"].value_counts())
