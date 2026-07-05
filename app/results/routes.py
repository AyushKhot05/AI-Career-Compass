import json
from flask import Blueprint, render_template, redirect, url_for, flash, session
from app.utils.db import get_db
from app.utils.auth_decorators import login_required
from app.engine.scorer import compute_recommendations
from app.engine.gap_analyzer import analyze_skill_gaps
from app.engine.roadmap import generate_roadmap
from app.ai.generator import generate_narrative

results_bp = Blueprint('results', __name__, url_prefix='/results')

@results_bp.route('/generate/<int:assessment_id>')
@login_required
def generate(assessment_id):
    """Run the scoring engine and save results."""
    db = get_db()

    # Verify ownership
    assessment = db.execute(
        'SELECT * FROM assessments WHERE id=? AND user_id=?',
        (assessment_id, session['user_id'])
    ).fetchone()
    if not assessment:
        flash('Assessment not found.', 'danger')
        return redirect(url_for('dashboard.index'))

    # Load all stage responses
    rows = db.execute(
        'SELECT stage, response_data FROM assessment_responses WHERE assessment_id=? ORDER BY stage',
        (assessment_id,)
    ).fetchall()
    responses = {row['stage']: json.loads(row['response_data']) for row in rows}

    # Load all careers
    career_rows = db.execute('SELECT * FROM careers').fetchall()
    careers = []
    for row in career_rows:
        c = dict(row)
        for field in ['interest_weights', 'required_skills', 'work_style_weights',
                      'goal_alignment', 'personality_tags', 'tools', 'certifications',
                      'learning_resources', 'key_skills', 'entry_skills', 'suggested_projects']:
            c[field] = json.loads(c[field]) if c[field] else {}
        careers.append(c)

    # Run scoring engine
    ranked = compute_recommendations(responses, careers)
    top_careers = ranked[:5]  # Store top 5

    # Clear old generated data for this assessment
    old_recs = db.execute(
        'SELECT id FROM recommendations WHERE assessment_id=?',
        (assessment_id,)
    ).fetchall()
    for old_rec in old_recs:
        db.execute('DELETE FROM roadmaps WHERE recommendation_id=?', (old_rec['id'],))
    db.execute('DELETE FROM recommendations WHERE assessment_id=?', (assessment_id,))

    # Save top 5 recommendations
    for rank, (career, score_data) in enumerate(top_careers, 1):
        # Skill gap analysis
        gaps = analyze_skill_gaps(responses.get(4, {}), career)

        # Roadmap
        roadmap = generate_roadmap(career, gaps, responses.get(5, {}), responses.get(1, {}))

        # AI narrative (optional)
        narrative = generate_narrative(career['title'], score_data, gaps, responses)

        db.execute(
            '''INSERT INTO recommendations 
               (assessment_id, career_id, compatibility_score, confidence,
                strengths, weaknesses, skill_gaps, score_breakdown, rank)
               VALUES (?,?,?,?,?,?,?,?,?)''',
            (
                assessment_id, career['id'],
                round(score_data['total'], 2),
                score_data['confidence'],
                json.dumps(score_data['strengths']),
                json.dumps(score_data['weaknesses']),
                json.dumps(gaps),
                json.dumps(score_data['breakdown']),
                rank
            )
        )
        rec_id = db.execute('SELECT last_insert_rowid()').fetchone()[0]

        db.execute(
            '''INSERT INTO roadmaps (recommendation_id, plan_6m, plan_1y, plan_2y, plan_4y, ai_narrative)
               VALUES (?,?,?,?,?,?)''',
            (
                rec_id,
                json.dumps(roadmap['6m']),
                json.dumps(roadmap['1y']),
                json.dumps(roadmap['2y']),
                json.dumps(roadmap['4y']),
                narrative
            )
        )

    # Mark assessment complete
    db.execute(
        'UPDATE assessments SET status=?, completed_at=CURRENT_TIMESTAMP WHERE id=?',
        ('completed', assessment_id)
    )
    db.commit()

    return redirect(url_for('results.recommendations', assessment_id=assessment_id))


@results_bp.route('/<int:assessment_id>')
@login_required
def recommendations(assessment_id):
    report = _load_recommendation_report(assessment_id)
    if not report:
        flash('Assessment not found.', 'danger')
        return redirect(url_for('dashboard.index'))

    return render_template(
        'results/recommendations.html',
        assessment_id=assessment_id,
        results=report['results'],
        interests=report['interests'],
        skills=report['skills']
    )


@results_bp.route('/<int:assessment_id>/pdf')
@login_required
def pdf_report(assessment_id):
    report = _load_recommendation_report(assessment_id)
    if not report:
        flash('Assessment not found.', 'danger')
        return redirect(url_for('dashboard.index'))

    return render_template(
        'results/pdf_report.html',
        assessment_id=assessment_id,
        results=report['results'],
        interests=report['interests'],
        skills=report['skills']
    )


@results_bp.route('/<int:assessment_id>/career/<int:rank>')
@login_required
def career_detail(assessment_id, rank):
    db = get_db()
    rec = db.execute(
        '''SELECT r.*, c.*, rm.plan_6m, rm.plan_1y, rm.plan_2y, rm.plan_4y, rm.ai_narrative
           FROM recommendations r
           JOIN careers c ON r.career_id = c.id
           LEFT JOIN roadmaps rm ON rm.recommendation_id = r.id
           WHERE r.assessment_id=? AND r.rank=?''',
        (assessment_id, rank)
    ).fetchone()
    if not rec:
        return redirect(url_for('results.recommendations', assessment_id=assessment_id))

    r = dict(rec)
    json_fields = ['strengths', 'weaknesses', 'skill_gaps', 'score_breakdown',
                   'interest_weights', 'required_skills', 'work_style_weights',
                   'goal_alignment', 'personality_tags', 'tools', 'certifications',
                   'learning_resources', 'key_skills', 'entry_skills', 'suggested_projects',
                   'plan_6m', 'plan_1y', 'plan_2y', 'plan_4y']
    for field in json_fields:
        if r.get(field):
            try:
                r[field] = json.loads(r[field])
            except Exception:
                pass

    return render_template(
        'results/career_detail.html',
        career=r,
        assessment_id=assessment_id,
        rank=rank
    )


def _load_recommendation_report(assessment_id):
    db = get_db()
    assessment = db.execute(
        'SELECT * FROM assessments WHERE id=? AND user_id=?',
        (assessment_id, session['user_id'])
    ).fetchone()
    if not assessment:
        return None

    recs = db.execute(
        '''SELECT r.*, c.title, c.category, c.description, c.avg_salary_inr,
                  c.avg_salary_usd, c.growth_rate, c.difficulty, c.key_skills,
                  c.personality_tags, c.tools
           FROM recommendations r
           JOIN careers c ON r.career_id = c.id
           WHERE r.assessment_id=?
           ORDER BY r.rank''',
        (assessment_id,)
    ).fetchall()

    results = []
    for rec in recs:
        row = dict(rec)
        for field in ['strengths', 'weaknesses', 'skill_gaps', 'score_breakdown']:
            row[field] = json.loads(row[field]) if row[field] else []
        for field in ['key_skills', 'personality_tags', 'tools']:
            row[field] = json.loads(row[field]) if row[field] else []
        results.append(row)

    stage2 = db.execute(
        'SELECT response_data FROM assessment_responses WHERE assessment_id=? AND stage=2',
        (assessment_id,)
    ).fetchone()
    interests = json.loads(stage2['response_data']) if stage2 else {}

    stage4 = db.execute(
        'SELECT response_data FROM assessment_responses WHERE assessment_id=? AND stage=4',
        (assessment_id,)
    ).fetchone()
    skills = json.loads(stage4['response_data']) if stage4 else {}

    return {
        'assessment': dict(assessment),
        'results': results,
        'interests': interests,
        'skills': skills,
    }
