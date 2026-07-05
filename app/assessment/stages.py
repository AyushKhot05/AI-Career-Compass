# Assessment stage definitions
# Stage metadata used by routes and templates

STAGES = [
    {
        'number': 1,
        'title': 'Academic Profile',
        'subtitle': 'Tell us about your educational background',
        'icon': 'graduation-cap',
        'fields': ['education_level', 'degree_field', 'current_year', 'gpa', 'existing_skills', 'certifications', 'projects_count']
    },
    {
        'number': 2,
        'title': 'Career Interests',
        'subtitle': 'Rate your interest in each domain (1 = Not interested, 5 = Very interested)',
        'icon': 'heart',
        'domains': [
            {'key': 'technology', 'label': 'Technology & Software', 'desc': 'Programming, apps, systems, AI, cloud'},
            {'key': 'design', 'label': 'Design & Creativity', 'desc': 'UI/UX, visual arts, branding, media'},
            {'key': 'research', 'label': 'Research & Science', 'desc': 'Data, experiments, publications, academia'},
            {'key': 'business', 'label': 'Business & Management', 'desc': 'Strategy, operations, entrepreneurship'},
            {'key': 'healthcare', 'label': 'Healthcare & Medicine', 'desc': 'Patient care, clinical data, public health'},
            {'key': 'finance', 'label': 'Finance & Economics', 'desc': 'Markets, investments, banking, fintech'},
            {'key': 'entrepreneurship', 'label': 'Entrepreneurship & Startups', 'desc': 'Building products, ventures, innovation'},
            {'key': 'government', 'label': 'Government & Public Policy', 'desc': 'Civic tech, policy, administration'},
            {'key': 'teaching', 'label': 'Education & Teaching', 'desc': 'Training, mentoring, content creation'},
        ]
    },
    {
        'number': 3,
        'title': 'Work Style',
        'subtitle': 'How strongly do these statements describe you? (1 = Strongly Disagree, 5 = Strongly Agree)',
        'icon': 'brain',
        'statements': [
            {'key': 'problem_solving', 'text': 'I enjoy solving complex, abstract problems.'},
            {'key': 'people_oriented', 'text': 'I get energy from working closely with people.'},
            {'key': 'structured', 'text': 'I prefer structured, well-defined tasks over open-ended ones.'},
            {'key': 'visual', 'text': 'I enjoy creating and working with visual content.'},
            {'key': 'mathematical', 'text': 'I find satisfaction in mathematical and quantitative thinking.'},
            {'key': 'creative', 'text': 'I often come up with unconventional, creative solutions.'},
            {'key': 'leadership', 'text': 'I naturally take charge and lead in group settings.'},
            {'key': 'detail_oriented', 'text': 'I pay close attention to details and accuracy.'},
            {'key': 'collaborative', 'text': 'I work best as part of a team.'},
            {'key': 'independent', 'text': 'I prefer working independently with autonomy.'},
            {'key': 'fast_paced', 'text': 'I thrive in fast-paced, dynamic environments.'},
            {'key': 'research_oriented', 'text': 'I enjoy deep research and reading before acting.'},
            {'key': 'communication', 'text': 'Writing and presenting ideas clearly comes naturally to me.'},
            {'key': 'analytical', 'text': 'I make decisions based on data and logical analysis.'},
            {'key': 'entrepreneurial', 'text': 'I often think about starting something of my own.'},
        ]
    },
    {
        'number': 4,
        'title': 'Skill Self-Assessment',
        'subtitle': 'Rate your current proficiency in each skill area',
        'icon': 'chart-bar',
        'skills': [
            {'key': 'python', 'label': 'Python Programming'},
            {'key': 'sql', 'label': 'SQL & Databases'},
            {'key': 'statistics', 'label': 'Statistics & Probability'},
            {'key': 'machine_learning', 'label': 'Machine Learning'},
            {'key': 'web_development', 'label': 'Web Development'},
            {'key': 'networking', 'label': 'Computer Networking'},
            {'key': 'cloud', 'label': 'Cloud Platforms (AWS/GCP/Azure)'},
            {'key': 'excel', 'label': 'Excel & Spreadsheets'},
            {'key': 'power_bi', 'label': 'Power BI / Tableau'},
            {'key': 'communication', 'label': 'Communication & Writing'},
            {'key': 'presentation', 'label': 'Presentation Skills'},
            {'key': 'data_analysis', 'label': 'Data Analysis'},
            {'key': 'leadership', 'label': 'Leadership & Team Management'},
            {'key': 'project_management', 'label': 'Project Management'},
            {'key': 'design_tools', 'label': 'Design Tools (Figma, Adobe)'},
            {'key': 'cybersecurity', 'label': 'Cybersecurity Fundamentals'},
            {'key': 'embedded_systems', 'label': 'Embedded Systems / Hardware'},
            {'key': 'mathematics', 'label': 'Advanced Mathematics'},
        ],
        'levels': [
            {'value': 0, 'label': 'No Experience'},
            {'value': 1, 'label': 'Beginner'},
            {'value': 2, 'label': 'Intermediate'},
            {'value': 3, 'label': 'Advanced'},
        ]
    },
    {
        'number': 5,
        'title': 'Career Goals',
        'subtitle': 'Help us understand what you want from your career',
        'icon': 'target',
        'questions': [
            {'key': 'salary_priority', 'type': 'scale', 'label': 'How important is a high salary to you?', 'min_label': 'Not important', 'max_label': 'Very important'},
            {'key': 'higher_studies', 'type': 'boolean', 'label': 'Are you considering higher studies (Masters/PhD)?'},
            {'key': 'startup_interest', 'type': 'boolean', 'label': 'Are you interested in joining or founding a startup?'},
            {'key': 'government_job', 'type': 'boolean', 'label': 'Are you interested in government/public sector jobs?'},
            {'key': 'research_interest', 'type': 'boolean', 'label': 'Are you interested in research roles or publications?'},
            {'key': 'remote_preference', 'type': 'scale', 'label': 'How important is remote work flexibility?', 'min_label': 'Prefer office', 'max_label': 'Prefer remote'},
            {'key': 'international', 'type': 'boolean', 'label': 'Are you open to international work opportunities?'},
            {'key': 'preferred_industries', 'type': 'multiselect', 'label': 'Which industries interest you most?', 'options': ['Technology', 'Finance', 'Healthcare', 'E-Commerce', 'Education', 'Manufacturing', 'Government', 'Media & Entertainment', 'Consulting', 'Startups']},
            {'key': 'timeline', 'type': 'select', 'label': 'When do you want to start your career?', 'options': ['Within 6 months', '6-12 months', '1-2 years', '2+ years']},
        ]
    }
]

STAGE_COUNT = len(STAGES)
