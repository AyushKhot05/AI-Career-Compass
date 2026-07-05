"""
Learning Roadmap Generator for AI Career Compass v2.0

Produces personalised, multi-horizon roadmaps (6 months, 1 year, 2 years, 4 years)
by intelligently combining skill gaps, career requirements, and user goals.

Each milestone is a dict:
    {
        'month':     str   – e.g. '1-2'
        'focus':     str   – short heading
        'actions':   list  – 3-4 concrete steps
        'milestone': str   – measurable outcome
        'type':      str   – 'skill' | 'project' | 'certification' | 'networking' | 'interview'
    }
"""


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _education_level(profile):
    edu = (profile.get('education_level') or '').lower()
    if 'phd' in edu or 'doctor' in edu:
        return 4
    if 'master' in edu or 'msc' in edu or 'mba' in edu:
        return 3
    if 'bachelor' in edu or 'bsc' in edu or 'btech' in edu or 'be' in edu:
        return 2
    if 'diploma' in edu:
        return 1
    return 0  # 10th / 12th


def _priority_gaps(gaps_report, n=3):
    """Return the top-n high/medium priority skill gaps."""
    all_gaps = gaps_report.get('skill_gaps', [])
    high = [g for g in all_gaps if g['priority'] == 'High']
    medium = [g for g in all_gaps if g['priority'] == 'Medium']
    selected = (high + medium)[:n]
    return selected


def _skill_action(gap):
    """Generate an action item for closing a skill gap."""
    skill = gap['skill']
    level_labels = {0: 'no experience', 1: 'beginner', 2: 'intermediate', 3: 'advanced'}
    target = level_labels.get(gap['required_level'], 'proficient')
    return f'Build {skill} from {level_labels.get(gap["user_level"], "beginner")} to {target} level'


# ---------------------------------------------------------------------------
# Roadmap builder
# ---------------------------------------------------------------------------

def generate_roadmap(career, gaps_report, goals, profile):
    """
    Generate a structured multi-horizon learning roadmap.

    Parameters
    ----------
    career       : dict  Career record from DB (with tools, certifications, key_skills)
    gaps_report  : dict  Output of gap_analyzer.analyze_skill_gaps()
    goals        : dict  Stage 5 response
    profile      : dict  Stage 1 response

    Returns
    -------
    dict with keys '6m', '1y', '2y', '4y', each a list of milestone dicts.
    """
    title = career.get('title', 'this career')
    tools = career.get('tools', []) or []
    certifications = career.get('certifications', []) or []
    key_skills = career.get('key_skills', []) or []
    entry_skills = career.get('entry_skills', []) or []
    suggested_projects = career.get('suggested_projects', []) or []

    top_gaps = _priority_gaps(gaps_report, n=4)
    current_skills = gaps_report.get('current_skills', [])
    edu_level = _education_level(profile)

    wants_higher_studies = goals.get('higher_studies', False)
    wants_research = goals.get('research_interest', False)
    wants_startup = goals.get('startup_interest', False)
    timeline = goals.get('timeline', '')

    # ------------------------------------------------------------------
    # 6-MONTH PLAN — Foundation & First Skills
    # ------------------------------------------------------------------
    plan_6m = []

    # Month 1-2: Fill biggest skill gaps
    if top_gaps:
        g = top_gaps[0]
        plan_6m.append({
            'month': '1–2',
            'focus': f'Core Skill: {g["skill"]}',
            'actions': [
                _skill_action(g),
                f'Complete one structured online course on {g["skill"]}',
                f'Practice daily for 30–45 minutes using hands-on exercises',
                f'Document progress in a personal learning log',
            ],
            'milestone': f'Comfortable working with {g["skill"]} at a beginner/intermediate level',
            'type': 'skill',
        })

    # Month 2-3: Second priority skill + first tool
    if len(top_gaps) > 1:
        g2 = top_gaps[1]
        first_tool = tools[0] if tools else 'core tools for this career'
        plan_6m.append({
            'month': '2–3',
            'focus': f'Skill: {g2["skill"]} & Tooling',
            'actions': [
                _skill_action(g2),
                f'Install and explore {first_tool}',
                f'Follow a beginner tutorial using {first_tool}',
                'Build a mini demo project combining both skills',
            ],
            'milestone': f'Working knowledge of {g2["skill"]} and {first_tool}',
            'type': 'skill',
        })

    # Month 3-4: First project
    first_project = suggested_projects[0] if suggested_projects else f'A portfolio project related to {title}'
    plan_6m.append({
        'month': '3–4',
        'focus': 'First Portfolio Project',
        'actions': [
            f'Plan and start: "{first_project}"',
            'Set up version control (Git/GitHub) for the project',
            'Break the project into 2-week sprints',
            'Seek feedback from online communities or mentors',
        ],
        'milestone': f'Completed first demonstrable project for {title} portfolio',
        'type': 'project',
    })

    # Month 5-6: Networking + Entry prep
    plan_6m.append({
        'month': '5–6',
        'focus': 'Community, LinkedIn & Entry Preparation',
        'actions': [
            f'Join {title}-focused communities on LinkedIn, Reddit, and Discord',
            'Set up or polish your LinkedIn profile with new skills',
            f'Research entry-level {title} job descriptions and note common requirements',
            'Attend at least one online webinar or local meetup',
        ],
        'milestone': 'Active in at least one professional community; LinkedIn profile updated',
        'type': 'networking',
    })

    # ------------------------------------------------------------------
    # 1-YEAR PLAN — Depth, Certifications & Real Projects
    # ------------------------------------------------------------------
    plan_1y = []

    # Month 6-8: Go deeper on the career's primary skills
    if key_skills:
        plan_1y.append({
            'month': '6–8',
            'focus': f'Deep Dive: {", ".join(key_skills[:2])}',
            'actions': [
                f'Complete an intermediate-to-advanced course on {key_skills[0]}',
                f'Study real-world case studies in {title} roles',
                f'Contribute to an open-source project related to {title}' if not wants_startup else f'Start prototyping a small product idea using {key_skills[0]}',
                'Build and document a second portfolio project',
            ],
            'milestone': f'Intermediate proficiency in {key_skills[0]}; two portfolio projects completed',
            'type': 'skill',
        })

    # Month 8-10: Certification
    first_cert = certifications[0] if certifications else f'a relevant {title} certification'
    plan_1y.append({
        'month': '8–10',
        'focus': f'Certification: {first_cert}',
        'actions': [
            f'Enrol in a prep course for {first_cert}',
            'Study using official documentation and practice exams',
            f'Schedule and sit the {first_cert} exam',
            'Add the certification to your LinkedIn and resume',
        ],
        'milestone': f'{first_cert} certification obtained',
        'type': 'certification',
    })

    # Month 10-12: Internship or freelance hunt
    if edu_level <= 2 and not wants_higher_studies:
        plan_1y.append({
            'month': '10–12',
            'focus': 'Internship / Freelance / Part-Time',
            'actions': [
                f'Apply to internships or part-time roles in {title}',
                'Tailor resume and cover letter for each application',
                'Practice mock interviews with peers or platforms like Pramp',
                'Complete at least one freelance or contract task on Fiverr/Upwork/Toptal',
            ],
            'milestone': 'First professional experience in the target role',
            'type': 'interview',
        })
    elif wants_higher_studies:
        plan_1y.append({
            'month': '10–12',
            'focus': 'Graduate School Preparation',
            'actions': [
                'Research and shortlist 5-8 relevant graduate programmes',
                'Prepare for entrance tests (GRE / GATE / GMAT as applicable)',
                'Draft a compelling Statement of Purpose',
                'Request recommendation letters from professors or supervisors',
            ],
            'milestone': 'Applications submitted to target graduate programmes',
            'type': 'skill',
        })

    # ------------------------------------------------------------------
    # 2-YEAR PLAN — Professional Entry & Specialisation
    # ------------------------------------------------------------------
    plan_2y = []

    plan_2y.append({
        'month': '12–15',
        'focus': 'Full-Time Job Search / First Role',
        'actions': [
            f'Apply aggressively to {title} positions (10+ applications per week)',
            f'Leverage your network and LinkedIn for referrals',
            'Complete domain-specific interview prep (algorithms, case studies, etc.)',
            'Negotiate compensation using salary benchmarks from LinkedIn Salary / Glassdoor',
        ],
        'milestone': 'Secured first full-time position in the target career',
        'type': 'interview',
    })

    plan_2y.append({
        'month': '15–18',
        'focus': 'Onboarding & Rapid Growth',
        'actions': [
            'Identify a mentor in your new workplace',
            f'Volunteer for projects that stretch your {title} skills',
            'Pursue the second certification on your list' if len(certifications) > 1 else 'Pursue an advanced certification',
            'Begin reading industry blogs, newsletters, and following thought leaders',
        ],
        'milestone': 'Positive performance review; second certification in progress',
        'type': 'skill',
    })

    second_project = suggested_projects[1] if len(suggested_projects) > 1 else f'An advanced {title} project for your portfolio'
    plan_2y.append({
        'month': '18–24',
        'focus': 'Specialisation & Second Project',
        'actions': [
            f'Choose a specialisation niche within {title}',
            f'Build a significant project: "{second_project}"',
            'Speak at a local meetup or publish a blog post / article',
            'Expand your professional network to 200+ relevant connections',
        ],
        'milestone': f'Recognised specialist within {title} niche; strong online presence',
        'type': 'project',
    })

    # ------------------------------------------------------------------
    # 4-YEAR PLAN — Leadership, Advanced Goals & Long-Term
    # ------------------------------------------------------------------
    plan_4y = []

    plan_4y.append({
        'month': '24–30',
        'focus': 'Senior-Level Skill Building',
        'actions': [
            f'Lead a cross-functional project as the {title} subject-matter expert',
            'Mentor a junior colleague or intern',
            'Obtain an advanced or leadership-focused certification',
            f'Contribute significantly to a high-visibility {title} initiative',
        ],
        'milestone': 'Promoted to senior or lead position; mentoring others',
        'type': 'skill',
    })

    if wants_startup:
        plan_4y.append({
            'month': '30–36',
            'focus': 'Entrepreneurial Exploration',
            'actions': [
                'Validate a business idea with potential customers (MVP approach)',
                'Join an accelerator programme or startup weekend',
                'Build a co-founder network',
                'Explore part-time consulting to test market demand',
            ],
            'milestone': 'MVP or side-project launched with real users',
            'type': 'project',
        })
    elif wants_research:
        plan_4y.append({
            'month': '30–36',
            'focus': 'Research & Publication',
            'actions': [
                'Identify a research problem in your specialisation',
                'Collaborate with academic institutions or research labs',
                'Submit a paper to a relevant conference or journal',
                'Apply for research grants or industry fellowships',
            ],
            'milestone': 'Published research paper or conference presentation',
            'type': 'skill',
        })
    else:
        plan_4y.append({
            'month': '30–36',
            'focus': 'Thought Leadership',
            'actions': [
                'Launch a technical blog, newsletter, or YouTube channel',
                'Speak at a regional or national conference',
                'Write a comprehensive guide or open-source contribution',
                'Build partnerships with professionals in adjacent fields',
            ],
            'milestone': 'Recognised voice in the community; 1000+ followers / readers',
            'type': 'networking',
        })

    plan_4y.append({
        'month': '36–48',
        'focus': 'Long-Term Career Vision',
        'actions': [
            'Set 5-year income and impact goals',
            f'Evaluate career pivot opportunities within and adjacent to {title}',
            'Build passive income streams (consulting, courses, writing)',
            'Review and update your entire professional portfolio',
        ],
        'milestone': 'Clear, documented 5-year career plan with measurable targets',
        'type': 'skill',
    })

    return {
        '6m': plan_6m,
        '1y': plan_1y,
        '2y': plan_2y,
        '4y': plan_4y,
    }
