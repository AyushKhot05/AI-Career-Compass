"""
Recommendation Scoring Engine for AI Career Compass v2.0

Computes a weighted compatibility score for each career against a user's
full 5-stage assessment profile and returns a ranked list.

Scoring formula:
    compatibility_score = (
        interest_score  * 0.25 +
        skill_score     * 0.25 +
        work_style_score* 0.20 +
        goal_score      * 0.15 +
        profile_bonus   * 0.15
    ) * 100   →  result as percentage 0–100
"""


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _norm(value, lo=1, hi=5):
    """Normalise a user rating (lo..hi) to 0..1."""
    if hi == lo:
        return 0.0
    return max(0.0, min(1.0, (value - lo) / (hi - lo)))


def _dot_product(user_dict, weight_dict, lo=1, hi=5):
    """Compute a normalised dot-product score between two dicts of equal keys."""
    total_weight = 0.0
    scored = 0.0
    for key, weight in weight_dict.items():
        user_val = user_dict.get(key, lo)
        normalised = _norm(user_val, lo, hi)
        scored += normalised * weight
        total_weight += weight
    if total_weight == 0:
        return 0.0
    return scored / total_weight


def _compute_interest_score(stage2, career):
    """
    Compare user's domain interest ratings (1-5) against the
    career's interest_weights (0-1).
    """
    interest_weights = career.get('interest_weights', {})
    if not interest_weights or not stage2:
        return 0.5  # neutral default

    total_weight = sum(interest_weights.values()) or 1.0
    scored = 0.0
    for domain, weight in interest_weights.items():
        user_rating = stage2.get(domain, 1)
        normalised = _norm(user_rating, 1, 5)
        scored += normalised * weight
    return scored / total_weight


def _compute_skill_score(stage4, career):
    """
    Compare user skill levels (0-3) against career required_skills (0-3).
    Score is based on how well the user meets each requirement,
    weighted by how important (required level) the skill is.
    """
    required_skills = career.get('required_skills', {})
    if not required_skills or not stage4:
        return 0.5

    total_importance = 0.0
    matched = 0.0

    for skill, required_level in required_skills.items():
        if required_level == 0:
            continue  # skill not needed for this career
        user_level = stage4.get(skill, 0)
        importance = required_level  # 1=basic, 2=intermediate, 3=advanced
        total_importance += importance
        # How much of the requirement does the user meet?
        ratio = min(1.0, user_level / required_level)
        matched += ratio * importance

    if total_importance == 0:
        return 0.5
    return matched / total_importance


def _compute_work_style_score(stage3, career):
    """
    Compare user's work style self-ratings (1-5) against
    career's work_style_weights (0-1).
    """
    work_style_weights = career.get('work_style_weights', {})
    if not work_style_weights or not stage3:
        return 0.5

    return _dot_product(stage3, work_style_weights, lo=1, hi=5)


def _compute_goal_score(stage5, career):
    """
    Match user career goal priorities against the career's
    goal_alignment vector.
    """
    goal_alignment = career.get('goal_alignment', {})
    if not goal_alignment or not stage5:
        return 0.5

    goal_map = {
        'high_salary':    _norm(stage5.get('salary_priority', 3), 1, 5),
        'higher_studies': 1.0 if stage5.get('higher_studies') else 0.0,
        'startup':        1.0 if stage5.get('startup_interest') else 0.0,
        'government_job': 1.0 if stage5.get('government_job') else 0.0,
        'research':       1.0 if stage5.get('research_interest') else 0.0,
        'remote_work':    _norm(stage5.get('remote_preference', 3), 1, 5),
        'international':  1.0 if stage5.get('international') else 0.0,
    }

    total_weight = sum(goal_alignment.values()) or 1.0
    scored = 0.0
    for goal, alignment_weight in goal_alignment.items():
        user_priority = goal_map.get(goal, 0.0)
        scored += user_priority * alignment_weight
    return scored / total_weight


def _compute_profile_bonus(stage1):
    """
    Small bonus based on objective profile signals:
      - education level
      - GPA
      - number of projects
    Returns a 0-1 score.
    """
    if not stage1:
        return 0.3  # neutral default

    bonus = 0.3  # base

    # Education level bonus
    education_map = {
        '10th':       0.0,
        '12th':       0.05,
        'diploma':    0.1,
        'bachelor':   0.2,
        'master':     0.3,
        'phd':        0.4,
    }
    edu = stage1.get('education_level', '').lower()
    for key, val in education_map.items():
        if key in edu:
            bonus += val
            break

    # GPA bonus (up to 0.15)
    try:
        raw_gpa = str(stage1.get('gpa', 0) or 0).replace('%', '').split('/')[0].strip()
        gpa = float(raw_gpa)
        if gpa >= 3.5 or gpa >= 8.5:   # 4.0 scale or 10 scale
            bonus += 0.15
        elif gpa >= 3.0 or gpa >= 7.5:
            bonus += 0.10
        elif gpa >= 2.5 or gpa >= 6.5:
            bonus += 0.05
    except (ValueError, TypeError):
        pass

    # Projects bonus (up to 0.15)
    try:
        raw_projects = str(stage1.get('projects_count', 0) or 0)
        if '+' in raw_projects:
            projects = int(raw_projects.replace('+', '').strip())
        elif '-' in raw_projects:
            projects = int(raw_projects.split('-')[-1].strip())
        else:
            projects = int(raw_projects)
        if projects >= 5:
            bonus += 0.15
        elif projects >= 3:
            bonus += 0.10
        elif projects >= 1:
            bonus += 0.05
    except (ValueError, TypeError):
        pass

    return min(1.0, bonus)


def _determine_confidence(responses):
    """Return 'High' / 'Medium' / 'Low' based on how many stages were completed."""
    completed = len([s for s in [1, 2, 3, 4, 5] if s in responses])
    if completed == 5:
        return 'High'
    elif completed >= 3:
        return 'Medium'
    return 'Low'


def _build_strengths(stage2, stage4, career):
    """Identify areas where the user aligns well with the career."""
    strengths = []

    interest_weights = career.get('interest_weights', {})
    if stage2 and interest_weights:
        top_interests = sorted(interest_weights.items(), key=lambda x: x[1], reverse=True)[:3]
        for domain, weight in top_interests:
            user_val = stage2.get(domain, 1)
            if user_val >= 4 and weight >= 0.5:
                label = domain.replace('_', ' ').title()
                strengths.append(f'High interest in {label}')

    required_skills = career.get('required_skills', {})
    if stage4 and required_skills:
        for skill, req_level in required_skills.items():
            user_level = stage4.get(skill, 0)
            if req_level >= 2 and user_level >= req_level:
                label = skill.replace('_', ' ').title()
                strengths.append(f'Strong {label} skills')

    return strengths[:5]  # cap at 5


def _build_weaknesses(stage4, career):
    """Identify skill gaps as weaknesses."""
    weaknesses = []
    required_skills = career.get('required_skills', {})
    if stage4 and required_skills:
        for skill, req_level in required_skills.items():
            user_level = stage4.get(skill, 0)
            if req_level >= 2 and user_level < req_level:
                label = skill.replace('_', ' ').title()
                gap = req_level - user_level
                if gap >= 2:
                    weaknesses.append(f'Significant gap in {label}')
                else:
                    weaknesses.append(f'Needs improvement in {label}')
    return weaknesses[:5]


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def compute_recommendations(responses, careers):
    """
    Compute compatibility scores for all careers and return a ranked list.

    Parameters
    ----------
    responses : dict
        Keys are stage numbers (1-5), values are the response dicts for each stage.
    careers : list[dict]
        Career records from the database.

    Returns
    -------
    list of (career_dict, score_data_dict) sorted by total score descending.

    score_data_dict keys:
        total       – float 0-100
        confidence  – 'High' | 'Medium' | 'Low'
        breakdown   – dict with each dimension score
        strengths   – list[str]
        weaknesses  – list[str]
    """
    stage1 = responses.get(1, {})
    stage2 = responses.get(2, {})
    stage3 = responses.get(3, {})
    stage4 = responses.get(4, {})
    stage5 = responses.get(5, {})

    confidence = _determine_confidence(responses)
    ranked = []

    for career in careers:
        interest_score   = _compute_interest_score(stage2, career)
        skill_score      = _compute_skill_score(stage4, career)
        work_style_score = _compute_work_style_score(stage3, career)
        goal_score       = _compute_goal_score(stage5, career)
        profile_bonus    = _compute_profile_bonus(stage1)

        total = (
            interest_score   * 0.25 +
            skill_score      * 0.25 +
            work_style_score * 0.20 +
            goal_score       * 0.15 +
            profile_bonus    * 0.15
        ) * 100

        score_data = {
            'total': round(total, 2),
            'confidence': confidence,
            'breakdown': {
                'interest':    round(interest_score * 100, 1),
                'skill':       round(skill_score * 100, 1),
                'work_style':  round(work_style_score * 100, 1),
                'goal':        round(goal_score * 100, 1),
                'profile':     round(profile_bonus * 100, 1),
            },
            'strengths': _build_strengths(stage2, stage4, career),
            'weaknesses': _build_weaknesses(stage4, career),
        }

        ranked.append((career, score_data))

    # Sort by total score descending
    ranked.sort(key=lambda x: x[1]['total'], reverse=True)
    return ranked
