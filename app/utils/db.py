import sqlite3
import json
from flask import current_app, g

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
            current_app.config['DATABASE_PATH'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    return g.db

def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def init_db(app):
    import os
    from app.database.schema import CREATE_TABLES_SQL
    from app.database.seed_careers import CAREERS

    db_path = app.config['DATABASE_PATH']
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    # Create tables
    for stmt in CREATE_TABLES_SQL:
        conn.execute(stmt)
    conn.commit()

    # Seed careers if empty
    count = conn.execute('SELECT COUNT(*) FROM careers').fetchone()[0]
    if count == 0:
        for career in CAREERS:
            conn.execute(
                '''INSERT INTO careers 
                   (title, category, description, avg_salary_inr, avg_salary_usd,
                    growth_rate, difficulty, interest_weights, required_skills,
                    work_style_weights, goal_alignment, personality_tags,
                    tools, certifications, learning_resources, key_skills,
                    entry_skills, suggested_projects)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
                (
                    career['title'], career['category'], career['description'],
                    career['avg_salary_inr'], career['avg_salary_usd'],
                    career['growth_rate'], career['difficulty'],
                    json.dumps(career['interest_weights']),
                    json.dumps(career['required_skills']),
                    json.dumps(career['work_style_weights']),
                    json.dumps(career['goal_alignment']),
                    json.dumps(career['personality_tags']),
                    json.dumps(career['tools']),
                    json.dumps(career['certifications']),
                    json.dumps(career['learning_resources']),
                    json.dumps(career['key_skills']),
                    json.dumps(career['entry_skills']),
                    json.dumps(career['suggested_projects'])
                )
            )
        conn.commit()

    conn.close()
    app.teardown_appcontext(close_db)
