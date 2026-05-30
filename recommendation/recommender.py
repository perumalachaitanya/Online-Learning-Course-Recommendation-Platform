from database.db import get_connection


def get_recommendations(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    # User Details
    cursor.execute(
        """
        SELECT *
        FROM users
        WHERE id = ?
        """,
        (user_id,)
    )

    user = cursor.fetchone()

    if not user:
        conn.close()
        return []

    user_skills = []

    if user["skills"]:
        user_skills = [
            skill.strip().lower()
            for skill in user["skills"].split(",")
        ]

    user_interests = []

    if user["interests"]:
        user_interests = [
            interest.strip().lower()
            for interest in user["interests"].split(",")
        ]

    # Already Enrolled Courses
    cursor.execute(
        """
        SELECT course_id
        FROM enrollments
        WHERE user_id = ?
        """,
        (user_id,)
    )

    enrolled_ids = [
        row["course_id"]
        for row in cursor.fetchall()
    ]

    # All Courses
    cursor.execute(
        """
        SELECT *
        FROM courses
        """
    )

    courses = cursor.fetchall()

    recommendations = []

    for course in courses:

        if course["id"] in enrolled_ids:
            continue

        score = 0

        course_skills = [
            skill.strip().lower()
            for skill in course["skills"].split(",")
        ]

        category = course["category"].lower()

        for skill in user_skills:

            if skill in course_skills:
                score += 2

        for interest in user_interests:

            if interest in category:
                score += 3

        if score > 0:

            recommendations.append(
                {
                    "course": course,
                    "score": score
                }
            )

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    conn.close()

    return recommendations