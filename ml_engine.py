
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load career skills dataset
data = pd.read_csv("dataset/career_skills.csv")

# Combine skills belonging to each career
career_data = data.groupby("career")["skill"].apply(
    lambda skills: " ".join(skills)
)

# Convert career skills into numerical values
vectorizer = TfidfVectorizer()
career_vectors = vectorizer.fit_transform(career_data)

def analyze_skills(student_skills):

    # Convert student skills into text
    student_text = " ".join(student_skills)

    # Convert student skills into numerical values
    student_vector = vectorizer.transform([student_text])

    # Calculate similarity with each career
    scores = cosine_similarity(
        student_vector,
        career_vectors
    )[0]

    # Display career similarity scores
    results = pd.DataFrame({
        "Career": career_data.index,
        "Similarity": scores
    })

    results["Similarity"] = (
        results["Similarity"] * 100
    ).round(2)

    results = results.sort_values(
        by="Similarity",
        ascending=False
    )

    return results


# Test student skills
student_skills = ["Java", "OOP", "Spring Boot"]

result = analyze_skills(student_skills)

print("STUDENT SKILLS:", student_skills)
print("\nCAREER MATCHING RESULTS:")
print(result.to_string(index=False))
