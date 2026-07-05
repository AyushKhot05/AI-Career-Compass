from flask import Blueprint, render_template

from app.utils.auth_decorators import admin_required
from app.utils.db import get_db


admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


@admin_bp.route('/')
@admin_required
def index():
    db = get_db()

    assessment_counts = db.execute(
        '''SELECT status, COUNT(*) AS count
           FROM assessments
           GROUP BY status'''
    ).fetchall()

    top_careers = db.execute(
        '''SELECT c.title, c.category, COUNT(r.id) AS matches,
                  ROUND(AVG(r.compatibility_score), 1) AS avg_score
           FROM recommendations r
           JOIN careers c ON c.id = r.career_id
           GROUP BY c.id
           ORDER BY matches DESC, avg_score DESC
           LIMIT 10'''
    ).fetchall()

    recent_assessments = db.execute(
        '''SELECT a.id, a.status, a.started_at, a.completed_at, u.username,
                  COUNT(r.id) AS recommendation_count
           FROM assessments a
           JOIN users u ON u.id = a.user_id
           LEFT JOIN recommendations r ON r.assessment_id = a.id
           GROUP BY a.id
           ORDER BY a.started_at DESC
           LIMIT 10'''
    ).fetchall()

    totals = {
        'users': db.execute('SELECT COUNT(*) FROM users').fetchone()[0],
        'assessments': db.execute('SELECT COUNT(*) FROM assessments').fetchone()[0],
        'completed': db.execute(
            "SELECT COUNT(*) FROM assessments WHERE status = 'completed'"
        ).fetchone()[0],
        'careers': db.execute('SELECT COUNT(*) FROM careers').fetchone()[0],
    }

    return render_template(
        'admin/index.html',
        totals=totals,
        assessment_counts=[dict(row) for row in assessment_counts],
        top_careers=[dict(row) for row in top_careers],
        recent_assessments=[dict(row) for row in recent_assessments],
    )
