import json
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.utils.db import get_db
from app.utils.auth_decorators import login_required
from app.assessment.stages import STAGES, STAGE_COUNT

assessment_bp = Blueprint('assessment', __name__, url_prefix='/assessment')


@assessment_bp.route('/start')
@login_required
def start():
    """Create a new assessment session and go to stage 1."""
    db = get_db()
    db.execute(
        'INSERT INTO assessments (user_id, status, current_stage) VALUES (?, ?, ?)',
        (session['user_id'], 'in_progress', 1)
    )
    db.commit()
    assessment_id = db.execute('SELECT last_insert_rowid()').fetchone()[0]
    session['assessment_id'] = assessment_id
    session['current_stage'] = 1
    return redirect(url_for('assessment.stage', stage_num=1))


@assessment_bp.route('/resume/<int:assessment_id>')
@login_required
def resume(assessment_id):
    """Restore an in-progress assessment into the session."""
    db = get_db()
    assessment = db.execute(
        '''SELECT id, current_stage, status
           FROM assessments
           WHERE id=? AND user_id=?''',
        (assessment_id, session['user_id'])
    ).fetchone()

    if not assessment:
        flash('Assessment not found.', 'danger')
        return redirect(url_for('dashboard.index'))

    if assessment['status'] == 'completed':
        return redirect(url_for('results.recommendations', assessment_id=assessment_id))

    current_stage = assessment['current_stage'] or 1
    current_stage = max(1, min(current_stage, STAGE_COUNT))
    session['assessment_id'] = assessment_id
    session['current_stage'] = current_stage
    return redirect(url_for('assessment.stage', stage_num=current_stage))


@assessment_bp.route('/stage/<int:stage_num>', methods=['GET', 'POST'])
@login_required
def stage(stage_num):
    """Handle each assessment stage."""
    if 'assessment_id' not in session:
        flash('Please start a new assessment.', 'warning')
        return redirect(url_for('dashboard.index'))

    if stage_num < 1 or stage_num > STAGE_COUNT:
        return redirect(url_for('dashboard.index'))

    stage_config = STAGES[stage_num - 1]
    assessment_id = session['assessment_id']

    if request.method == 'POST':
        # Collect all form data
        response_data = {}
        form = request.form

        if stage_num == 1:
            response_data = {
                'education_level': form.get('education_level', ''),
                'degree_field': form.get('degree_field', ''),
                'current_year': form.get('current_year', ''),
                'gpa': form.get('gpa', ''),
                'existing_skills': form.get('existing_skills', ''),
                'certifications': form.get('certifications', ''),
                'projects_count': form.get('projects_count', '0'),
            }
        elif stage_num == 2:
            response_data = {}
            for domain in stage_config['domains']:
                key = domain['key']
                response_data[key] = int(form.get(key, 1))
        elif stage_num == 3:
            response_data = {}
            for stmt in stage_config['statements']:
                key = stmt['key']
                response_data[key] = int(form.get(key, 3))
        elif stage_num == 4:
            response_data = {}
            for skill in stage_config['skills']:
                key = skill['key']
                response_data[key] = int(form.get(key, 0))
        elif stage_num == 5:
            response_data = {
                'salary_priority': int(form.get('salary_priority', 3)),
                'higher_studies': form.get('higher_studies') == 'yes',
                'startup_interest': form.get('startup_interest') == 'yes',
                'government_job': form.get('government_job') == 'yes',
                'research_interest': form.get('research_interest') == 'yes',
                'remote_preference': int(form.get('remote_preference', 3)),
                'international': form.get('international') == 'yes',
                'preferred_industries': form.getlist('preferred_industries'),
                'timeline': form.get('timeline', ''),
            }

        # Save or update this stage's response
        db = get_db()
        if stage_num == 1:
            db.execute(
                '''INSERT INTO profiles
                   (user_id, education_level, degree_field, current_year, gpa,
                    existing_skills, certifications, projects_count, updated_at)
                   VALUES (?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP)
                   ON CONFLICT(user_id) DO UPDATE SET
                       education_level=excluded.education_level,
                       degree_field=excluded.degree_field,
                       current_year=excluded.current_year,
                       gpa=excluded.gpa,
                       existing_skills=excluded.existing_skills,
                       certifications=excluded.certifications,
                       projects_count=excluded.projects_count,
                       updated_at=CURRENT_TIMESTAMP''',
                (
                    session['user_id'],
                    response_data['education_level'],
                    response_data['degree_field'],
                    response_data['current_year'],
                    response_data['gpa'],
                    response_data['existing_skills'],
                    response_data['certifications'],
                    response_data['projects_count'],
                )
            )

        existing = db.execute(
            'SELECT id FROM assessment_responses WHERE assessment_id=? AND stage=?',
            (assessment_id, stage_num)
        ).fetchone()

        if existing:
            db.execute(
                'UPDATE assessment_responses SET response_data=? WHERE id=?',
                (json.dumps(response_data), existing['id'])
            )
        else:
            db.execute(
                'INSERT INTO assessment_responses (assessment_id, stage, response_data) VALUES (?,?,?)',
                (assessment_id, stage_num, json.dumps(response_data))
            )

        # Update current stage tracker
        next_stage = stage_num + 1
        db.execute(
            'UPDATE assessments SET current_stage=? WHERE id=?',
            (min(next_stage, STAGE_COUNT + 1), assessment_id)
        )
        db.commit()

        if next_stage > STAGE_COUNT:
            # All stages complete — generate results
            return redirect(url_for('results.generate', assessment_id=assessment_id))
        else:
            flash(f'Stage {stage_num} saved!', 'success')
            return redirect(url_for('assessment.stage', stage_num=next_stage))

    # GET — render stage template
    # Load previously saved data for this stage (if re-visiting)
    db = get_db()
    saved = db.execute(
        'SELECT response_data FROM assessment_responses WHERE assessment_id=? AND stage=?',
        (assessment_id, stage_num)
    ).fetchone()
    prefill = json.loads(saved['response_data']) if saved else {}

    return render_template(
        f'assessment/stage{stage_num}.html',
        stage=stage_config,
        stage_num=stage_num,
        stage_count=STAGE_COUNT,
        progress=int((stage_num - 1) / STAGE_COUNT * 100),
        prefill=prefill
    )
