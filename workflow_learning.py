import json
from sklearn.cluster import KMeans
import joblib

# Load recorded activities
with open("activities.json", "r") as file:
    activities = json.load(file)

# Extract mouse coordinates
data = []

for activity in activities:
    if activity["type"] == "mouse_click":
        data.append([activity["x"], activity["y"]])

# Check if enough data is available
if len(set(map(tuple, data))) < 3:
    print("Record more clicks at different positions.")
    exit()

# Create the ML model
model = KMeans(n_clusters=3, random_state=42)

# Train the model
model.fit(data)

# Display identified groups
print("Identified activity groups:")

for i, center in enumerate(model.cluster_centers_):
    print("Group", i + 1, ":", center)

# Save the trained model
joblib.dump(model, "workflow_model.pkl")

print("Model trained successfully!")