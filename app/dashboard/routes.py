import json
from flask import Blueprint, render_template, redirect, url_for, session, request, jsonify, flash
from app.utils.db import get_db
from app.utils.auth_decorators import login_required

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def home():
    if 'user_id' in session:
        return redirect(url_for('dashboard.index'))
    return redirect(url_for('auth.login'))

@dashboard_bp.route('/dashboard')
@login_required
def index():
    db = get_db()
    user_id = session['user_id']

    # Assessment history
    assessments = db.execute(
        '''SELECT a.id, a.status, a.current_stage, a.started_at, a.completed_at,
                  COUNT(r.id) as rec_count
           FROM assessments a
           LEFT JOIN recommendations r ON r.assessment_id = a.id
           WHERE a.user_id=?
           GROUP BY a.id
           ORDER BY a.started_at DESC''',
        (user_id,)
    ).fetchall()

    # Latest completed assessment recommendations
    latest_recs = []
    latest_assessment = None
    for a in assessments:
        if a['status'] == 'completed':
            latest_assessment = dict(a)
            recs = db.execute(
                '''SELECT r.compatibility_score, r.rank, c.title, c.category, c.growth_rate
                   FROM recommendations r
                   JOIN careers c ON r.career_id = c.id
                   WHERE r.assessment_id=?
                   ORDER BY r.rank LIMIT 5''',
                (a['id'],)
            ).fetchall()
            latest_recs = [dict(r) for r in recs]
            break

    # Saved careers
    saved = db.execute(
        '''SELECT c.id, c.title, c.category, c.avg_salary_inr, c.growth_rate
           FROM saved_careers sc
           JOIN careers c ON sc.career_id = c.id
           WHERE sc.user_id=?''',
        (user_id,)
    ).fetchall()

    # Skills from latest assessment stage 4
    skills = {}
    if latest_assessment:
        s4 = db.execute(
            'SELECT response_data FROM assessment_responses WHERE assessment_id=? AND stage=4',
            (latest_assessment['id'],)
        ).fetchone()
        skills = json.loads(s4['response_data']) if s4 else {}

    return render_template(
        'dashboard/index.html',
        assessments=[dict(a) for a in assessments],
        latest_recs=latest_recs,
        latest_assessment=latest_assessment,
        saved_careers=[dict(s) for s in saved],
        skills=skills
    )


@dashboard_bp.route('/careers/explore')
@login_required
def explore_careers():
    db = get_db()
    category = request.args.get('category', '')
    search = request.args.get('q', '')

    query = 'SELECT * FROM careers'
    params = []
    if category:
        query += ' WHERE category=?'
        params.append(category)
    if search:
        connector = 'AND' if category else 'WHERE'
        query += f' {connector} title LIKE ?'
        params.append(f'%{search}%')
    query += ' ORDER BY title'

    careers = db.execute(query, params).fetchall()
    categories = db.execute('SELECT DISTINCT category FROM careers ORDER BY category').fetchall()

    return render_template(
        'dashboard/explore.html',
        careers=[dict(c) for c in careers],
        categories=[r['category'] for r in categories],
        selected_category=category,
        search=search
    )


@dashboard_bp.route('/careers/save/<int:career_id>', methods=['POST'])
@login_required
def save_career(career_id):
    db = get_db()
    exists = db.execute('SELECT id FROM careers WHERE id=?', (career_id,)).fetchone()
    if not exists:
        return jsonify({'error': 'Career not found'}), 404

    saved = db.execute(
        'SELECT id FROM saved_careers WHERE user_id=? AND career_id=?',
        (session['user_id'], career_id)
    ).fetchone()

    if saved:
        db.execute(
            'DELETE FROM saved_careers WHERE user_id=? AND career_id=?',
            (session['user_id'], career_id)
        )
        db.commit()
        return jsonify({'status': 'unsaved'})

    try:
        db.execute(
            'INSERT INTO saved_careers (user_id, career_id) VALUES (?,?)',
            (session['user_id'], career_id)
        )
        db.commit()
        return jsonify({'status': 'saved'})
    except Exception:
        db.rollback()
        return jsonify({'error': 'Could not save career'}), 500
