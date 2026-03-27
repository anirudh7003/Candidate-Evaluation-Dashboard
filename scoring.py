def calculate_final_score(skill_scores, experience):
    if not skill_scores:
        return 0
    avg_score = sum(skill_scores) / len(skill_scores)
    return round((avg_score * 0.7) + (experience * 0.3), 2)