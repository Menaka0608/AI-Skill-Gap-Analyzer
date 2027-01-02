
# AI-Powered Skill Gap Analyzer & Learning Path Recommender

## Project Overview

The AI-Powered Skill Gap Analyzer is a web-based application that helps students identify the skills they need to develop for their desired careers.

It compares the student's existing skills with the required skills for a selected career and calculates the skill match percentage.

It also identifies missing skills and provides a personalized learning roadmap.

## Objectives

- Analyze students' existing skills.
- Identify matched and missing skills.
- Calculate career skill match percentage.
- Recommend a personalized learning roadmap.
- Store student analysis records using SQLite.
- Display previous analysis records.

## Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- TF-IDF
- Cosine Similarity
- HTML
- CSS
- JavaScript
- Chart.js
- SQLite

## Career Options

The system supports five career paths:

1. Data Analyst
2. Python Developer
3. AI Engineer
4. Web Developer
5. Java Developer

## Project Features

### 1. Student Details
Students can enter their name, select a target career, and provide their existing skills.

### 2. Skill Gap Analysis
The system compares student skills with career requirements and identifies matched and missing skills.

### 3. Skill Match Percentage
Calculates the percentage of required career skills already matched by the student.

### 4. Learning Roadmap
Provides learning recommendations for missing skills.

### 5. Dashboard
Displays skill analysis results and a doughnut chart showing matched and missing skills.

### 6. Analysis History
Stores student analysis details in an SQLite database and displays previous records.

## Project Structure

```text
AI_Skill_Gap_Analyzer/
│
├── dataset/
│   └── career_skills.csv
│
├── templates/
│   ├── index.html
│   ├── result.html
│   └── history.html
│
├── static/
│   └── style.css
│
├── app.py
├── ml_engine.py
├── skill_gap.py
├── test_dataset.py
├── .gitignore
└── README.md
```

## How to Run the Project

### Step 1: Install Python

Install Python 3.11 or above.

### Step 2: Install Required Libraries

```bash
pip install flask pandas scikit-learn matplotlib
```

### Step 3: Run the Application

```bash
python app.py
```

### Step 4: Open in Browser

```text
http://127.0.0.1:5000/
```

## How It Works

1. Student enters personal details and existing skills.
2. Student selects a target career.
3. The system analyzes the submitted skills.
4. Matched and missing skills are identified.
5. Skill match percentage is calculated.
6. Personalized learning recommendations are displayed.
7. Analysis details are stored in SQLite.
8. Students can view their previous analysis records.

## Expected Output

- Career skill match percentage.
- List of matched skills.
- List of missing skills.
- Personalized learning roadmap.
- Skills comparison chart.
- Student analysis history.

## Conclusion

The AI-Powered Skill Gap Analyzer helps students understand their current skill levels and identify the skills required for their desired careers.

It provides learning recommendations and helps students plan their career development.
