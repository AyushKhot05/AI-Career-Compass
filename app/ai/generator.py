import json
from flask import current_app


def generate_narrative(career_title, score_data, skill_gaps, responses):
    """Generate an AI narrative explaining the career recommendation.
    Falls back to a structured template if the API is unavailable.
    """
    try:
        api_key = current_app.config.get('GEMINI_API_KEY', '')
        model_name = current_app.config.get('GEMINI_MODEL', 'gemini-2.0-flash')
        if not api_key:
            return _fallback_narrative(career_title, score_data, skill_gaps)

        import google.generativeai as genai
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(model_name)

        top_gaps = [g['skill'] for g in skill_gaps.get('skill_gaps', [])[:3]] if isinstance(skill_gaps, dict) else []
        strengths = score_data.get('strengths', [])

        prompt = (
            f"You are a professional career counselor. A student has completed a multi-dimensional career assessment.\n\n"
            f"Career Match: {career_title}\n"
            f"Compatibility: {score_data.get('total', 0):.1f}%\n"
            f"Key Strengths: {', '.join(strengths[:3])}\n"
            f"Skill Gaps to Address: {', '.join(top_gaps)}\n\n"
            f"In 3-4 concise sentences, explain WHY this career aligns with this student's profile and what they should focus on. "
            f"Be encouraging but honest. Do NOT start with 'Based on your assessment...' — be more creative. "
            f"Do NOT say the student 'should become' this — frame it as alignment and fit."
        )

        response = model.generate_content(prompt)
        return response.text.strip()

    except Exception:
        return _fallback_narrative(career_title, score_data, skill_gaps)


def _fallback_narrative(career_title, score_data, skill_gaps):
    """Template-based narrative when AI is unavailable."""
    score = score_data.get('total', 0)
    strengths = score_data.get('strengths', [])
    gaps = skill_gaps.get('skill_gaps', []) if isinstance(skill_gaps, dict) else []
    top_gap = gaps[0]['skill'] if gaps else 'key technical skills'

    if score >= 75:
        fit = 'strong'
    elif score >= 55:
        fit = 'good'
    else:
        fit = 'moderate'

    strength_text = f"Your {strengths[0]} and {strengths[1]}" if len(strengths) >= 2 else "Your profile"

    return (
        f"{strength_text} show a {fit} alignment with the {career_title} career path. "
        f"Your interest patterns and work style preferences match well with what professionals in this field report. "
        f"Focusing on {top_gap} would significantly strengthen your readiness. "
        f"This is a career path worth exploring seriously given your current trajectory."
    )
