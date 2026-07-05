CREATE_TABLES_SQL = [
    # Users table
    '''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        is_admin INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''',
    # Student profiles
    '''
    CREATE TABLE IF NOT EXISTS profiles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER UNIQUE NOT NULL,
        full_name TEXT,
        age INTEGER,
        city TEXT,
        education_level TEXT,
        degree_field TEXT,
        current_year TEXT,
        gpa REAL,
        bio TEXT,
        existing_skills TEXT,
        certifications TEXT,
        projects_count INTEGER DEFAULT 0,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''',
    # Assessment sessions
    '''
    CREATE TABLE IF NOT EXISTS assessments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        status TEXT DEFAULT 'in_progress',
        current_stage INTEGER DEFAULT 1,
        started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        completed_at TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    ''',
    # Stage responses stored as JSON
    '''
    CREATE TABLE IF NOT EXISTS assessment_responses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        assessment_id INTEGER NOT NULL,
        stage INTEGER NOT NULL,
        response_data TEXT NOT NULL,
        submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (assessment_id) REFERENCES assessments(id)
    )
    ''',
    # Career database (seeded)
    '''
    CREATE TABLE IF NOT EXISTS careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT,
        avg_salary_inr INTEGER,
        avg_salary_usd INTEGER,
        growth_rate TEXT,
        difficulty TEXT,
        interest_weights TEXT,
        required_skills TEXT,
        work_style_weights TEXT,
        goal_alignment TEXT,
        personality_tags TEXT,
        tools TEXT,
        certifications TEXT,
        learning_resources TEXT,
        key_skills TEXT,
        entry_skills TEXT,
        suggested_projects TEXT
    )
    ''',
    # Recommendation results
    '''
    CREATE TABLE IF NOT EXISTS recommendations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        assessment_id INTEGER NOT NULL,
        career_id INTEGER NOT NULL,
        compatibility_score REAL NOT NULL,
        confidence TEXT NOT NULL,
        strengths TEXT,
        weaknesses TEXT,
        skill_gaps TEXT,
        score_breakdown TEXT,
        rank INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (assessment_id) REFERENCES assessments(id),
        FOREIGN KEY (career_id) REFERENCES careers(id)
    )
    ''',
    # Learning roadmaps
    '''
    CREATE TABLE IF NOT EXISTS roadmaps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        recommendation_id INTEGER NOT NULL,
        plan_6m TEXT,
        plan_1y TEXT,
        plan_2y TEXT,
        plan_4y TEXT,
        ai_narrative TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (recommendation_id) REFERENCES recommendations(id)
    )
    ''',
    # Saved careers
    '''
    CREATE TABLE IF NOT EXISTS saved_careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        career_id INTEGER NOT NULL,
        saved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        UNIQUE(user_id, career_id),
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (career_id) REFERENCES careers(id)
    )
    '''
]
