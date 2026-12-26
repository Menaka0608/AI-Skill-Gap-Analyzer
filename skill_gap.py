import pandas as pd

# Load career skills dataset
data = pd.read_csv("dataset/career_skills.csv")


def analyze_skill_gap(target_career, student_skills):

    # Get required skills for selected career
    required_skills = data[
        data["career"] == target_career
    ]["skill"].tolist()

    # Match student skills
    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in
        [s.lower() for s in student_skills]
    ]

    # Find missing skills
    missing_skills = [
        skill for skill in required_skills
        if skill not in matched_skills
    ]

    # Calculate skill match percentage
    match_percentage = (
        len(matched_skills) / len(required_skills)
    ) * 100

        # Learning roadmap recommendations
    roadmap = {
        "Java": "Learn Java basics and OOP concepts",
        "OOP": "Practice classes, objects and inheritance",
        "SQL": "Learn SQL queries, joins and database operations",
        "Git": "Learn Git commands and GitHub basics",
        "Data Structures": "Practice arrays, lists and searching",
        "Exception Handling": "Learn try, except and error handling",
        "Debugging": "Practice finding and fixing code errors",
        "Spring Boot": "Learn Spring Boot and build REST APIs",
        "Python": "Learn Python basics and problem solving",
        "Excel": "Practice formulas, charts and pivot tables",
        "Power BI": "Learn dashboards and data visualization",
        "Statistics": "Learn mean, median and probability",
        "Data Visualization": "Practice charts and graphs",
        "Pandas": "Learn data cleaning using Pandas",
        "NumPy": "Practice arrays and numerical operations",
        "Machine Learning": "Learn ML algorithms and model building",
        "Deep Learning": "Learn neural networks basics",
        "TensorFlow": "Practice building models using TensorFlow",
        "NLP": "Learn text processing and NLP basics",
        "HTML": "Learn HTML tags and webpage structure",
        "CSS": "Practice styling webpages using CSS",
        "JavaScript": "Learn JavaScript basics and DOM",
        "Flask": "Build web applications using Flask",
        "REST API": "Learn API requests and responses"
    }

    learning_roadmap = {
        skill: roadmap.get(skill, "Learn the basics and practice projects")
        for skill in missing_skills
    }

    return {
        "Career": target_career,
        "Matched Skills": matched_skills,
        "Missing Skills": missing_skills,
        "Match Percentage": round(match_percentage, 2),
        "Learning Roadmap": learning_roadmap
    }


# Test the function
student_skills = ["Java", "OOP", "Spring Boot"]

result = analyze_skill_gap(
    "Java Developer",
    student_skills
)

print("SKILL GAP ANALYSIS")
print("-------------------")
print("Target Career:", result["Career"])
print("Matched Skills:", result["Matched Skills"])
print("Missing Skills:", result["Missing Skills"])
print("Match Percentage:", result["Match Percentage"], "%")

print("\nLEARNING ROADMAP:")
for skill, recommendation in result["Learning Roadmap"].items():
    print(skill, ":", recommendation)

   