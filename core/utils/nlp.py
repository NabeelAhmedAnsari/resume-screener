# core/utils/nlp.py

SKILLS_LIST = [
    # Languages
    "Python", "Java", "JavaScript", "TypeScript", "C++", "C#", "Go", "Rust",
    "Ruby", "PHP", "Swift", "Kotlin", "R", "Scala", "HTML", "CSS",

    # Frameworks & Libraries
    "Django", "Flask", "FastAPI", "React", "Vue", "Angular", "Node.js",
    "Spring", "Laravel", "Rails", "Express",

    # Databases
    "SQL", "PostgreSQL", "MySQL", "MongoDB", "Redis", "SQLite",
    "Oracle", "Cassandra", "Firebase",

    # Data & ML
    "Machine Learning", "Deep Learning", "NLP", "TensorFlow", "PyTorch",
    "scikit-learn", "Pandas", "NumPy", "Matplotlib", "Keras",
    "TF-IDF", "spaCy", "NLTK", "OpenCV", "Spark", "Hadoop",

    # DevOps & Tools
    "Docker", "Kubernetes", "AWS", "Azure", "GCP", "Git", "Linux",
    "CI/CD", "Jenkins", "Terraform", "Ansible",

    # Other
    "REST API", "GraphQL", "Agile", "Scrum", "Figma", "Jira",
    "Power BI", "Tableau", "Excel",
]


def extract_skills(text: str) -> list:
    """Return list of skills found in the text."""
    text_lower = text.lower()
    found = [skill for skill in SKILLS_LIST if skill.lower() in text_lower]
    return list(set(found))  # remove duplicates