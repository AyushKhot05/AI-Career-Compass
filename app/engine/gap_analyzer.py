"""
Skill Gap Analyzer for AI Career Compass v2.0

Compares a user's current skill levels (from Stage 4) against a career's
required skill levels and produces a structured gap report with priorities,
estimated learning durations, and suggested resources.
"""

# ---------------------------------------------------------------------------
# Resource suggestions per skill
# ---------------------------------------------------------------------------

SKILL_RESOURCES = {
    'python': {
        'courses': ['Python for Everybody – Coursera', 'Automate the Boring Stuff – Free online', '100 Days of Code Python – Udemy'],
        'platforms': ['Codecademy', 'LeetCode', 'HackerRank'],
        'books': ['Python Crash Course – Eric Matthes', 'Fluent Python – Luciano Ramalho'],
    },
    'sql': {
        'courses': ['SQL for Data Science – Coursera', 'The Complete SQL Bootcamp – Udemy', 'Mode SQL Tutorial – Free'],
        'platforms': ['SQLZoo', 'LeetCode', 'HackerRank SQL'],
        'books': ['Learning SQL – Alan Beaulieu', 'SQL Cookbook – Anthony Molinaro'],
    },
    'statistics': {
        'courses': ['Statistics with Python – Coursera', 'Khan Academy Statistics – Free', 'Think Stats – Free textbook'],
        'platforms': ['Khan Academy', 'edX', 'MIT OpenCourseWare'],
        'books': ['Statistics – Freedman, Pisani & Purves', 'Naked Statistics – Charles Wheelan'],
    },
    'machine_learning': {
        'courses': ['Machine Learning Specialization – Coursera (Andrew Ng)', 'Fast.ai Practical Deep Learning – Free', 'ML A-Z – Udemy'],
        'platforms': ['Kaggle', 'Google Colab', 'Papers with Code'],
        'books': ['Hands-On ML with Scikit-Learn & TensorFlow – Géron', 'Pattern Recognition and ML – Bishop'],
    },
    'web_development': {
        'courses': ['The Web Developer Bootcamp – Udemy', 'Full-Stack Open – Free (University of Helsinki)', 'CS50W – edX'],
        'platforms': ['freeCodeCamp', 'The Odin Project', 'MDN Web Docs'],
        'books': ['JavaScript: The Good Parts – Douglas Crockford', 'You Don\'t Know JS – Kyle Simpson'],
    },
    'networking': {
        'courses': ['Computer Networking – Google / Coursera', 'Cisco CCNA Prep – Udemy', 'Network+ Prep – Professor Messer (Free)'],
        'platforms': ['Cisco NetAcad', 'INE', 'TryHackMe'],
        'books': ['Computer Networks – Tanenbaum', 'Network Warrior – Gary Donahue'],
    },
    'cloud': {
        'courses': ['AWS Cloud Practitioner – A Cloud Guru', 'Google Cloud Associate Engineer – Coursera', 'Azure Fundamentals – Microsoft Learn (Free)'],
        'platforms': ['AWS Free Tier', 'Google Cloud Free Tier', 'Microsoft Learn'],
        'books': ['AWS in Action – Michael Wittig', 'Google Cloud Platform in Action – Geewax'],
    },
    'excel': {
        'courses': ['Excel Skills for Business – Coursera', 'Microsoft Excel – Data Analysis and Dashboards – Udemy'],
        'platforms': ['ExcelJet', 'Chandoo.org', 'Microsoft Support'],
        'books': ['Excel 2021 Bible – John Walkenbach', 'Data Analysis Using Excel – Conrad Carlberg'],
    },
    'power_bi': {
        'courses': ['Microsoft Power BI Desktop – Udemy', 'Power BI Essential Training – LinkedIn Learning', 'DAX in Power BI – SQLBI (Free)'],
        'platforms': ['Microsoft Learn', 'SQLBI', 'Guy in a Cube (YouTube)'],
        'books': ['The Definitive Guide to DAX – Russo & Ferrari', 'Power BI Cookbook – Brett Powell'],
    },
    'communication': {
        'courses': ['Improve Your English Communication Skills – Coursera', 'Business English Communication – edX', 'Technical Writing – Google (Coursera)'],
        'platforms': ['Toastmasters', 'Grammarly', 'Hemingway App'],
        'books': ['On Writing Well – William Zinsser', 'Made to Stick – Chip & Dan Heath'],
    },
    'presentation': {
        'courses': ['Presentation Skills – Coursera', 'Public Speaking – Udemy', 'TED Speaker Masterclass'],
        'platforms': ['Toastmasters', 'LinkedIn Learning', 'Canva'],
        'books': ['Talk Like TED – Carmine Gallo', 'Resonate – Nancy Duarte'],
    },
    'data_analysis': {
        'courses': ['Google Data Analytics Certificate – Coursera', 'Data Analysis with Python – Coursera', 'Applied Data Science with Python – Coursera'],
        'platforms': ['Kaggle', 'DataCamp', 'Mode Analytics'],
        'books': ['Python for Data Analysis – Wes McKinney', 'Data Science from Scratch – Joel Grus'],
    },
    'leadership': {
        'courses': ['Inspiring and Motivating Individuals – Coursera', 'Leadership Principles – edX (HarvardX)', 'The Science of Leadership – Coursera'],
        'platforms': ['LinkedIn Learning', 'MindTools', 'Harvard ManageMentor'],
        'books': ['Leaders Eat Last – Simon Sinek', 'The Five Dysfunctions of a Team – Patrick Lencioni'],
    },
    'project_management': {
        'courses': ['Google Project Management Certificate – Coursera', 'PMP Exam Prep – Udemy', 'Agile with Atlassian Jira – Coursera'],
        'platforms': ['PMI.org', 'Atlassian University', 'Asana Academy'],
        'books': ['A Guide to the PMBOK – PMI', 'Scrum: The Art of Doing Twice the Work in Half the Time – Sutherland'],
    },
    'design_tools': {
        'courses': ['UI / UX Design Specialization – Coursera', 'Figma for Beginners – YouTube / Figma', 'Adobe XD Tutorial – YouTube'],
        'platforms': ['Figma Community', 'Dribbble', 'Behance'],
        'books': ['The Design of Everyday Things – Don Norman', 'Refactoring UI – Adam Wathan & Steve Schoger'],
    },
    'cybersecurity': {
        'courses': ['Google Cybersecurity Certificate – Coursera', 'CompTIA Security+ – Udemy', 'Ethical Hacking – Udemy'],
        'platforms': ['TryHackMe', 'HackTheBox', 'Cybrary'],
        'books': ['The Web Application Hacker\'s Handbook', 'Hacking: The Art of Exploitation – Jon Erickson'],
    },
    'embedded_systems': {
        'courses': ['Embedded Systems – edX (UTAustinX)', 'Arduino and Raspberry Pi – Udemy', 'Introduction to FPGA Design – Coursera'],
        'platforms': ['Arduino.cc', 'Raspberry Pi Foundation', 'SparkFun Learn'],
        'books': ['Making Embedded Systems – Elecia White', 'The Art of Electronics – Horowitz & Hill'],
    },
    'mathematics': {
        'courses': ['Mathematics for Machine Learning – Coursera', 'Linear Algebra – MIT OpenCourseWare (Free)', 'Calculus – Khan Academy (Free)'],
        'platforms': ['Khan Academy', 'Brilliant.org', 'MIT OpenCourseWare'],
        'books': ['Mathematics for Machine Learning – Deisenroth et al. (Free PDF)', '3Blue1Brown series (YouTube)'],
    },
}

# Weeks required to close a gap by step size
GAP_WEEKS = {
    (0, 1): (4, 6),    # none → beginner
    (0, 2): (12, 16),  # none → intermediate
    (0, 3): (28, 36),  # none → advanced
    (1, 2): (8, 12),   # beginner → intermediate
    (1, 3): (20, 28),  # beginner → advanced
    (2, 3): (16, 24),  # intermediate → advanced
}


def _weeks_to_close(user_level, required_level):
    key = (user_level, required_level)
    lo, hi = GAP_WEEKS.get(key, (8, 12))
    return f'{lo}–{hi} weeks'


def _priority(required_level):
    if required_level == 3:
        return 'High'
    elif required_level == 2:
        return 'Medium'
    return 'Low'


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def analyze_skill_gaps(user_skills, career):
    """
    Produce a structured gap report.

    Parameters
    ----------
    user_skills : dict
        Stage 4 response — skill keys mapped to user levels (0-3).
    career : dict
        Career record with 'required_skills' (dict of skill → required level).

    Returns
    -------
    dict with keys:
        current_skills  – list[str]  skills user already meets or exceeds
        skill_gaps      – list[dict] with details for each gap
        missing_skills  – list[str]  skills with no experience at all that the career needs
        resources       – dict  top-3 gap → resource suggestion dict
    """
    required_skills = career.get('required_skills', {})
    if not required_skills:
        return {
            'current_skills': [],
            'skill_gaps': [],
            'missing_skills': [],
            'resources': {},
        }

    current_skills = []
    skill_gaps = []
    missing_skills = []

    for skill, required_level in required_skills.items():
        if required_level == 0:
            continue  # not needed

        user_level = user_skills.get(skill, 0)
        label = skill.replace('_', ' ').title()

        if user_level >= required_level:
            # User meets or exceeds the requirement
            current_skills.append(label)
        else:
            # There is a gap
            gap_entry = {
                'skill': label,
                'skill_key': skill,
                'user_level': user_level,
                'required_level': required_level,
                'gap': required_level - user_level,
                'priority': _priority(required_level),
                'estimated_weeks': _weeks_to_close(user_level, required_level),
            }
            skill_gaps.append(gap_entry)

            if user_level == 0:
                missing_skills.append(label)

    # Sort gaps: High priority first, then by gap size
    priority_order = {'High': 0, 'Medium': 1, 'Low': 2}
    skill_gaps.sort(key=lambda x: (priority_order[x['priority']], -x['gap']))

    # Build resource suggestions for top 3 gaps
    resources = {}
    for gap in skill_gaps[:3]:
        skill_key = gap['skill_key']
        if skill_key in SKILL_RESOURCES:
            resources[gap['skill']] = SKILL_RESOURCES[skill_key]

    return {
        'current_skills': current_skills,
        'skill_gaps': skill_gaps,
        'missing_skills': missing_skills,
        'resources': resources,
    }
