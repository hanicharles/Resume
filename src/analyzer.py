import os
from src.file_handler import read_file_content

def extract_skills_from_file(file_path):
    """
    Extract skills from resume text file
    Handle various formats and edge cases
    """
    skills = []
    try:
        content = read_file_content(file_path).strip()

        # Multiple parsing strategies
        if ',' in content:
            skills = [skill.strip() for skill in content.split(',')]
        elif '\n' in content:
            skills = [skill.strip() for skill in content.split('\n') if skill.strip()]
        elif ';' in content:
            skills = [skill.strip() for skill in content.split(';')]
        else:
            # Try to parse as single skill
            if content:
                skills = [content]

        # Clean and validate skills
        skills = [skill for skill in skills if skill and skill.lower() != 'none']

    except Exception as e:
        return None  # Signal parsing failure

    return skills

def determine_eligibility(skills):
    """
    Enhanced eligibility with detailed status
    """
    if skills is None:
        return {"status": "INVALID RESUME FILE", "count": 0}

    skill_count = len(skills)

    if skill_count == 0:
        status = "REJECTED"
        message = "No skills found in resume"
    elif 1 <= skill_count <= 2:
        status = "NOT ELIGIBLE"
        message = f"Found only {skill_count} skill(s)"
    elif 3 <= skill_count <= 6:
        status = "ELIGIBLE"
        message = f"Found {skill_count} relevant skills"
    else:
        status = "HIGHLY ELIGIBLE"
        message = f"Excellent profile with {skill_count} skills"

    return {
        "status": status,
        "count": skill_count,
        "message": message,
        "skills": skills
    }

from datetime import datetime

def validate_skills(skills_list):
    """Filter out non-skill items"""
    # This list could be moved to config in a real app
    common_skills = ["python", "java", "javascript", "sql", "aws",
                     "docker", "react", "nodejs", "mongodb", "git"]
    validated = []
    if not skills_list:
        return []

    for skill in skills_list:
        # Remove common filler words
        if len(skill) > 2 and skill.lower() not in ["na", "none", "null", "nil"]:
            validated.append(skill)
    return validated

def categorize_skills(skills):
    """Categorize skills for better insights"""
    categories = {
        "Programming": [],
        "Frameworks": [],
        "Databases": [],
        "Tools": [],
        "Cloud": [],
        "Soft Skills": [],
        "Uncategorized": []
    }

    # Simple keyword based categorization
    keywords = {
        "Programming": ["python", "java", "c++", "c#", "ruby", "go", "rust", "php", "javascript", "typescript", "swift", "kotlin"],
        "Frameworks": ["react", "angular", "vue", "django", "flask", "spring", "express", "laravel"],
        "Databases": ["sql", "mysql", "postgresql", "mongodb", "redis", "oracle", "cassandra"],
        "Tools": ["git", "docker", "kubernetes", "jenkins", "jira", "maven", "gradle"],
        "Cloud": ["aws", "azure", "gcp", "google cloud", "amazon web services"],
        "Soft Skills": ["communication", "teamwork", "leadership", "problem solving", "agile", "scrum"]
    }

    if not skills:
        return categories

    for skill in skills:
        skill_lower = skill.lower()
        categorized = False
        for category, keys in keywords.items():
            if any(k in skill_lower for k in keys):
                categories[category].append(skill)
                categorized = True
                break

        if not categorized:
            categories["Uncategorized"].append(skill)

    return categories

def generate_report(result, output_format="txt"):
    """Generate comprehensive report"""
    report = f"""
    RESUME ANALYSIS REPORT
    {'='*50}
    Analysis Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    Skill Count: {result['count']}
    Status: {result['status']}
    Message: {result['message']}

    Extracted Skills:
    {'-'*30}
    """

    for i, skill in enumerate(result.get('skills', []), 1):
        report += f"{i}. {skill}\n"

    # Add recommendations
    report += f"""
    {'='*50}
    RECOMMENDATIONS:
    """

    if result['status'] == "REJECTED":
        report += "• Add specific technical skills to your resume\n"
        report += "• Use comma-separated format for skills\n"
    elif result['status'] == "NOT ELIGIBLE":
        report += "• Consider adding more relevant technical skills\n"
        report += "• Aim for at least 3-6 skills for eligibility\n"
    else:
        report += "• Your profile looks good!\n"

    return report

def batch_analyze_resumes(directory_path):
    """Process multiple resumes in batch"""
    results = []
    valid_extensions = ['.txt']

    if not os.path.exists(directory_path):
        return []

    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)

        if any(file_path.endswith(ext) for ext in valid_extensions):
            try:
                skills = extract_skills_from_file(file_path)
                validated_skills = validate_skills(skills)
                eligibility = determine_eligibility(validated_skills)

                results.append({
                    "filename": filename,
                    "result": eligibility
                })
            except Exception as e:
                results.append({
                    "filename": filename,
                    "error": str(e)
                })

    return results
