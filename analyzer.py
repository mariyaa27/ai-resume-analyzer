import re

def extract_keywords(text):
    text = text.lower()

    words = re.findall(r'\b[a-zA-Z+#.]+\b', text)

    stopwords = {
        "the", "and", "or", "a", "an", "to", "of", "in",
        "for", "with", "on", "is", "are", "you", "we",
        "will", "be", "as", "at", "by", "from"
    }

    keywords = []

    for word in words:
        if word not in stopwords and len(word) > 2:
            keywords.append(word)

    return list(set(keywords))


def calculate_keyword_match(resume_text, job_description):

    resume_text = resume_text.lower()

    job_keywords = extract_keywords(job_description)

    found_keywords = []
    missing_keywords = []

    for keyword in job_keywords:

        if keyword in resume_text:
            found_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)

    if len(job_keywords) == 0:
        score = 0
    else:
        score = round(
            len(found_keywords) / len(job_keywords) * 100
        )

    return score, found_keywords, missing_keywords


def generate_basic_feedback(score, missing_keywords):

    feedback = []

    if score >= 80:
        feedback.append("Strong alignment with the job description.")

    elif score >= 50:
        feedback.append("Moderate alignment with the job description.")

    else:
        feedback.append("Low alignment with the job description.")

    if missing_keywords:
        feedback.append(
            "Missing important keywords: "
            + ", ".join(missing_keywords[:10])
        )

    feedback.append(
        "Tailor your resume specifically for each job application."
    )

    feedback.append(
        "Use measurable achievements and relevant technologies."
    )

    return feedback