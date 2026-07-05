"""
AI Career Compass v2.0 — Career Seed Data
25 structured career profiles with complete vector data for the recommendation engine.
"""

CAREERS = [
    # ============================================================
    # 1. Software Engineer
    # ============================================================
    {
        "title": "Software Engineer",
        "category": "Technology",
        "description": "Design, develop, and maintain software systems and applications. Work on backend APIs, system architecture, microservices, and performance optimization.",
        "avg_salary_inr": 1200000,
        "avg_salary_usd": 95000,
        "growth_rate": "Very High",
        "difficulty": "Medium-High",
        "interest_weights": {"technology": 0.9, "design": 0.2, "research": 0.3, "business": 0.2, "healthcare": 0.1, "finance": 0.1, "entrepreneurship": 0.4, "government": 0.1, "teaching": 0.2},
        "required_skills": {"python": 3, "sql": 2, "statistics": 1, "machine_learning": 0, "web_development": 2, "networking": 1, "cloud": 2, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 1, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 1, "embedded_systems": 0, "mathematics": 2},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.3, "structured": 0.7, "visual": 0.2, "mathematical": 0.7, "creative": 0.5, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.6, "independent": 0.7, "fast_paced": 0.7, "research_oriented": 0.4, "communication": 0.5, "analytical": 0.9, "entrepreneurial": 0.3},
        "goal_alignment": {"high_salary": 0.8, "higher_studies": 0.3, "startup": 0.6, "government_job": 0.1, "research": 0.3, "remote_work": 0.9, "international": 0.8},
        "personality_tags": ["Analytical", "Logical", "Detail-oriented", "Problem-solver"],
        "tools": ["Git", "Docker", "VS Code / IntelliJ", "AWS / GCP / Azure", "Kubernetes", "PostgreSQL", "Linux"],
        "certifications": ["AWS Certified Developer", "Google Cloud Professional Developer", "Oracle Java Certified"],
        "learning_resources": {
            "courses": ["CS50 (Harvard, free)", "The Odin Project", "MIT 6.006 Algorithms"],
            "books": ["Clean Code – Robert Martin", "The Pragmatic Programmer", "Designing Data-Intensive Applications"],
            "platforms": ["LeetCode", "HackerRank", "GitHub", "GeeksforGeeks"]
        },
        "key_skills": ["Data Structures & Algorithms", "System Design", "OOP", "REST APIs", "Version Control"],
        "entry_skills": ["Python or Java basics", "Git basics", "Basic SQL", "HTML/CSS fundamentals"],
        "suggested_projects": ["Build a REST API with Flask/FastAPI", "Create a URL shortener with Redis", "Implement a CI/CD pipeline with GitHub Actions", "Build a real-time chat app"]
    },

    # ============================================================
    # 2. Data Scientist
    # ============================================================
    {
        "title": "Data Scientist",
        "category": "Data & AI",
        "description": "Extract insights from complex datasets using statistical analysis, machine learning, and data visualization. Build predictive models and communicate findings to business stakeholders.",
        "avg_salary_inr": 1400000,
        "avg_salary_usd": 110000,
        "growth_rate": "Very High",
        "difficulty": "High",
        "interest_weights": {"technology": 0.8, "design": 0.1, "research": 0.9, "business": 0.5, "healthcare": 0.4, "finance": 0.6, "entrepreneurship": 0.3, "government": 0.2, "teaching": 0.3},
        "required_skills": {"python": 3, "sql": 3, "statistics": 3, "machine_learning": 2, "web_development": 0, "networking": 0, "cloud": 1, "excel": 2, "power_bi": 2, "communication": 2, "presentation": 2, "data_analysis": 3, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 3},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.4, "structured": 0.7, "visual": 0.5, "mathematical": 0.9, "creative": 0.5, "leadership": 0.3, "detail_oriented": 0.8, "collaborative": 0.5, "independent": 0.8, "fast_paced": 0.5, "research_oriented": 0.9, "communication": 0.6, "analytical": 1.0, "entrepreneurial": 0.2},
        "goal_alignment": {"high_salary": 0.8, "higher_studies": 0.7, "startup": 0.4, "government_job": 0.2, "research": 0.8, "remote_work": 0.7, "international": 0.7},
        "personality_tags": ["Curious", "Analytical", "Mathematical", "Detail-oriented", "Research-driven"],
        "tools": ["Python (Pandas, NumPy, Scikit-learn)", "Jupyter Notebooks", "SQL", "Tableau / Power BI", "Spark"],
        "certifications": ["IBM Data Science Professional", "Google Data Analytics", "Coursera ML Specialization"],
        "learning_resources": {
            "courses": ["Machine Learning by Andrew Ng (Coursera)", "IBM Data Science Specialization", "Fast.ai"],
            "books": ["Python for Data Analysis – Wes McKinney", "The Elements of Statistical Learning", "Hands-On ML with Scikit-Learn"],
            "platforms": ["Kaggle", "DataCamp", "Towards Data Science"]
        },
        "key_skills": ["Statistics & Probability", "Machine Learning", "Python", "SQL", "Data Visualization", "Storytelling with Data"],
        "entry_skills": ["Python basics", "Excel", "Basic statistics (mean, std, distributions)", "SQL fundamentals"],
        "suggested_projects": ["Titanic survival prediction (Kaggle)", "Stock price forecasting with LSTM", "Customer churn analysis with EDA", "Build a recommendation system"]
    },

    # ============================================================
    # 3. Machine Learning Engineer
    # ============================================================
    {
        "title": "Machine Learning Engineer",
        "category": "Data & AI",
        "description": "Bridge the gap between data science and production software. Build, train, and deploy ML models at scale with robust MLOps pipelines.",
        "avg_salary_inr": 1800000,
        "avg_salary_usd": 135000,
        "growth_rate": "Very High",
        "difficulty": "High",
        "interest_weights": {"technology": 0.9, "design": 0.1, "research": 0.8, "business": 0.3, "healthcare": 0.3, "finance": 0.4, "entrepreneurship": 0.4, "government": 0.1, "teaching": 0.2},
        "required_skills": {"python": 3, "sql": 2, "statistics": 3, "machine_learning": 3, "web_development": 1, "networking": 1, "cloud": 3, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 2, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 3},
        "work_style_weights": {"problem_solving": 1.0, "people_oriented": 0.2, "structured": 0.8, "visual": 0.3, "mathematical": 1.0, "creative": 0.5, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.5, "independent": 0.8, "fast_paced": 0.6, "research_oriented": 0.9, "communication": 0.4, "analytical": 1.0, "entrepreneurial": 0.3},
        "goal_alignment": {"high_salary": 0.9, "higher_studies": 0.6, "startup": 0.5, "government_job": 0.1, "research": 0.7, "remote_work": 0.8, "international": 0.8},
        "personality_tags": ["Deeply analytical", "Mathematical", "Systems thinker", "Detail-oriented"],
        "tools": ["TensorFlow", "PyTorch", "MLflow", "Kubernetes", "Docker", "AWS SageMaker", "Feature Store"],
        "certifications": ["AWS Machine Learning Specialty", "Google ML Engineer Professional", "Deep Learning Specialization (deeplearning.ai)"],
        "learning_resources": {
            "courses": ["Deep Learning Specialization by Andrew Ng", "Full Stack Deep Learning", "MLOps Specialization (Coursera)"],
            "books": ["Deep Learning – Goodfellow", "Designing ML Systems – Chip Huyen", "Pattern Recognition & ML – Bishop"],
            "platforms": ["Kaggle", "Papers With Code", "HuggingFace"]
        },
        "key_skills": ["Deep Learning", "MLOps", "Model Deployment", "Python", "Mathematics (Linear Algebra, Calculus)", "Cloud Platforms"],
        "entry_skills": ["Python (NumPy, Pandas)", "Basic ML algorithms", "Statistics fundamentals", "Git"],
        "suggested_projects": ["Train image classifier with PyTorch", "Deploy ML model as REST API", "Build an MLOps pipeline with MLflow", "Fine-tune a Transformer model"]
    },

    # ============================================================
    # 4. AI / LLM Engineer
    # ============================================================
    {
        "title": "AI / LLM Engineer",
        "category": "Data & AI",
        "description": "Develop applications powered by large language models. Work with prompt engineering, RAG architectures, fine-tuning, and LLM-based product integration.",
        "avg_salary_inr": 2000000,
        "avg_salary_usd": 150000,
        "growth_rate": "Very High",
        "difficulty": "High",
        "interest_weights": {"technology": 0.95, "design": 0.2, "research": 0.9, "business": 0.4, "healthcare": 0.3, "finance": 0.4, "entrepreneurship": 0.6, "government": 0.1, "teaching": 0.3},
        "required_skills": {"python": 3, "sql": 1, "statistics": 2, "machine_learning": 3, "web_development": 1, "networking": 1, "cloud": 2, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 2, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 1, "embedded_systems": 0, "mathematics": 2},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.3, "structured": 0.7, "visual": 0.3, "mathematical": 0.8, "creative": 0.7, "leadership": 0.3, "detail_oriented": 0.8, "collaborative": 0.6, "independent": 0.8, "fast_paced": 0.9, "research_oriented": 0.9, "communication": 0.5, "analytical": 0.9, "entrepreneurial": 0.5},
        "goal_alignment": {"high_salary": 0.9, "higher_studies": 0.5, "startup": 0.7, "government_job": 0.05, "research": 0.8, "remote_work": 0.9, "international": 0.9},
        "personality_tags": ["Innovative", "Research-driven", "Systems thinker", "Fast learner"],
        "tools": ["LangChain", "HuggingFace Transformers", "OpenAI API", "Pinecone / Weaviate (Vector DBs)", "FastAPI", "Docker"],
        "certifications": ["HuggingFace NLP Course (free)", "DeepLearning.AI LLM Specialization", "Google Gemini API Developer"],
        "learning_resources": {
            "courses": ["LLM Bootcamp (Full Stack Deep Learning)", "Building Systems with ChatGPT API (deeplearning.ai)", "Attention is All You Need (paper)"],
            "books": ["Attention Transformers – Denis Rothman", "Natural Language Processing with Transformers – Lewis Tunstall"],
            "platforms": ["HuggingFace Hub", "Papers With Code", "Arxiv (cs.CL section)"]
        },
        "key_skills": ["Prompt Engineering", "RAG Architecture", "LLM Fine-tuning", "Python", "Vector Databases", "API Integration"],
        "entry_skills": ["Python programming", "REST APIs", "Basic NLP concepts", "Cloud fundamentals"],
        "suggested_projects": ["Build a RAG chatbot with LangChain + Pinecone", "Fine-tune LLaMA on custom dataset", "Create an AI code review assistant", "Build a document Q&A system"]
    },

    # ============================================================
    # 5. Cloud Engineer
    # ============================================================
    {
        "title": "Cloud Engineer",
        "category": "Infrastructure",
        "description": "Design and manage cloud infrastructure at scale. Architect solutions on AWS, GCP, or Azure using services like EC2, S3, Lambda, VPC, and implement Infrastructure as Code.",
        "avg_salary_inr": 1500000,
        "avg_salary_usd": 120000,
        "growth_rate": "Very High",
        "difficulty": "Medium-High",
        "interest_weights": {"technology": 0.9, "design": 0.1, "research": 0.2, "business": 0.3, "healthcare": 0.1, "finance": 0.2, "entrepreneurship": 0.3, "government": 0.2, "teaching": 0.1},
        "required_skills": {"python": 2, "sql": 1, "statistics": 0, "machine_learning": 0, "web_development": 1, "networking": 3, "cloud": 3, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 0, "leadership": 1, "project_management": 2, "design_tools": 0, "cybersecurity": 2, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.3, "structured": 0.9, "visual": 0.2, "mathematical": 0.4, "creative": 0.3, "leadership": 0.4, "detail_oriented": 0.9, "collaborative": 0.6, "independent": 0.7, "fast_paced": 0.7, "research_oriented": 0.4, "communication": 0.5, "analytical": 0.8, "entrepreneurial": 0.3},
        "goal_alignment": {"high_salary": 0.8, "higher_studies": 0.2, "startup": 0.5, "government_job": 0.2, "research": 0.2, "remote_work": 0.9, "international": 0.8},
        "personality_tags": ["Systematic", "Detail-oriented", "Reliable", "Methodical"],
        "tools": ["AWS (EC2, S3, Lambda, VPC)", "Terraform", "Kubernetes", "Docker", "Ansible", "CloudFormation"],
        "certifications": ["AWS Solutions Architect Associate", "Google Associate Cloud Engineer", "Azure Administrator AZ-104"],
        "learning_resources": {
            "courses": ["AWS Cloud Practitioner (free tier labs)", "Terraform Crash Course (freeCodeCamp)", "A Cloud Guru"],
            "books": ["Cloud Architecture Patterns – Bill Wilder", "AWS Well-Architected Framework (official)"],
            "platforms": ["AWS Free Tier", "Linux Foundation LFX", "Qwiklabs"]
        },
        "key_skills": ["Cloud Platforms (AWS/GCP/Azure)", "Infrastructure as Code", "Networking", "Security Groups", "Cost Optimization", "Kubernetes"],
        "entry_skills": ["Linux command line basics", "Networking fundamentals (TCP/IP)", "Git", "Basic Python scripting"],
        "suggested_projects": ["Deploy 3-tier web app on AWS", "Build IaC with Terraform", "Set up Kubernetes cluster on GKE", "Implement serverless API with Lambda"]
    },

    # ============================================================
    # 6. DevOps Engineer
    # ============================================================
    {
        "title": "DevOps Engineer",
        "category": "Infrastructure",
        "description": "Bridge development and operations by automating CI/CD pipelines, managing deployments, monitoring systems, and ensuring high availability of production services.",
        "avg_salary_inr": 1400000,
        "avg_salary_usd": 110000,
        "growth_rate": "High",
        "difficulty": "Medium-High",
        "interest_weights": {"technology": 0.9, "design": 0.1, "research": 0.2, "business": 0.2, "healthcare": 0.1, "finance": 0.1, "entrepreneurship": 0.3, "government": 0.2, "teaching": 0.2},
        "required_skills": {"python": 2, "sql": 1, "statistics": 0, "machine_learning": 0, "web_development": 1, "networking": 3, "cloud": 3, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 0, "leadership": 1, "project_management": 2, "design_tools": 0, "cybersecurity": 2, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.4, "structured": 0.9, "visual": 0.2, "mathematical": 0.3, "creative": 0.4, "leadership": 0.4, "detail_oriented": 0.9, "collaborative": 0.8, "independent": 0.6, "fast_paced": 0.9, "research_oriented": 0.3, "communication": 0.6, "analytical": 0.8, "entrepreneurial": 0.3},
        "goal_alignment": {"high_salary": 0.7, "higher_studies": 0.2, "startup": 0.5, "government_job": 0.2, "research": 0.1, "remote_work": 0.9, "international": 0.7},
        "personality_tags": ["Collaborative", "Systematic", "Reliable", "Automation-focused"],
        "tools": ["Jenkins / GitHub Actions", "Docker", "Kubernetes", "Prometheus + Grafana", "Ansible", "Terraform"],
        "certifications": ["CKA (Certified Kubernetes Administrator)", "AWS DevOps Professional", "HashiCorp Terraform Associate"],
        "learning_resources": {
            "courses": ["DevOps Bootcamp (Nana Janashia, YouTube)", "Docker & Kubernetes (Udemy – Stephen Grider)", "Linux Foundation CI/CD"],
            "books": ["The Phoenix Project", "Site Reliability Engineering (Google, free online)"],
            "platforms": ["GitHub", "Play with Kubernetes", "KodeKloud"]
        },
        "key_skills": ["CI/CD Pipelines", "Docker & Kubernetes", "Linux Administration", "Cloud Platforms", "Monitoring & Alerting", "Shell Scripting"],
        "entry_skills": ["Linux basics", "Git", "Basic Python/Bash scripting", "Networking concepts"],
        "suggested_projects": ["Build a CI/CD pipeline with GitHub Actions", "Deploy microservices on Kubernetes", "Set up Prometheus/Grafana monitoring", "Automate server provisioning with Ansible"]
    },

    # ============================================================
    # 7. Cybersecurity Analyst
    # ============================================================
    {
        "title": "Cybersecurity Analyst",
        "category": "Security",
        "description": "Protect organizational systems from cyber threats. Conduct vulnerability assessments, incident response, penetration testing, and implement security policies.",
        "avg_salary_inr": 1200000,
        "avg_salary_usd": 95000,
        "growth_rate": "Very High",
        "difficulty": "Medium-High",
        "interest_weights": {"technology": 0.8, "design": 0.1, "research": 0.5, "business": 0.3, "healthcare": 0.2, "finance": 0.3, "entrepreneurship": 0.2, "government": 0.6, "teaching": 0.2},
        "required_skills": {"python": 2, "sql": 1, "statistics": 1, "machine_learning": 0, "web_development": 1, "networking": 3, "cloud": 2, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 2, "data_analysis": 1, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 3, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.3, "structured": 0.8, "visual": 0.2, "mathematical": 0.4, "creative": 0.6, "leadership": 0.4, "detail_oriented": 1.0, "collaborative": 0.5, "independent": 0.7, "fast_paced": 0.7, "research_oriented": 0.7, "communication": 0.5, "analytical": 0.9, "entrepreneurial": 0.2},
        "goal_alignment": {"high_salary": 0.7, "higher_studies": 0.3, "startup": 0.3, "government_job": 0.7, "research": 0.5, "remote_work": 0.6, "international": 0.6},
        "personality_tags": ["Meticulous", "Analytical", "Ethical hacker mindset", "Detail-oriented"],
        "tools": ["Kali Linux", "Wireshark", "Metasploit", "Burp Suite", "Nmap", "SIEM (Splunk / QRadar)"],
        "certifications": ["CompTIA Security+", "CEH (Certified Ethical Hacker)", "CISSP (senior level)", "eJPT (eLearnSecurity)"],
        "learning_resources": {
            "courses": ["Google Cybersecurity Certificate", "TryHackMe", "Cybersecurity for Everyone (Coursera)"],
            "books": ["The Web Application Hacker's Handbook", "Hacking: The Art of Exploitation"],
            "platforms": ["TryHackMe", "HackTheBox", "PortSwigger Web Security Academy"]
        },
        "key_skills": ["Network Security", "Penetration Testing", "Incident Response", "Vulnerability Assessment", "Cryptography", "SIEM Tools"],
        "entry_skills": ["Networking fundamentals (OSI model, TCP/IP)", "Linux basics", "Basic Python", "Understanding of web technologies"],
        "suggested_projects": ["Home lab with pfSense firewall", "CTF (Capture the Flag) challenges", "Web app pentest on DVWA", "Build a SIEM dashboard with Splunk"]
    },

    # ============================================================
    # 8. Product Manager
    # ============================================================
    {
        "title": "Product Manager",
        "category": "Business",
        "description": "Own the product roadmap from ideation to launch. Gather user requirements, prioritize features, coordinate between engineering and design, and measure product success using data.",
        "avg_salary_inr": 1600000,
        "avg_salary_usd": 125000,
        "growth_rate": "High",
        "difficulty": "Medium-High",
        "interest_weights": {"technology": 0.6, "design": 0.5, "research": 0.5, "business": 0.9, "healthcare": 0.2, "finance": 0.3, "entrepreneurship": 0.8, "government": 0.2, "teaching": 0.3},
        "required_skills": {"python": 0, "sql": 2, "statistics": 1, "machine_learning": 0, "web_development": 1, "networking": 0, "cloud": 0, "excel": 2, "power_bi": 1, "communication": 3, "presentation": 3, "data_analysis": 2, "leadership": 3, "project_management": 3, "design_tools": 1, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.9, "structured": 0.6, "visual": 0.5, "mathematical": 0.3, "creative": 0.7, "leadership": 0.9, "detail_oriented": 0.6, "collaborative": 0.9, "independent": 0.4, "fast_paced": 0.8, "research_oriented": 0.6, "communication": 1.0, "analytical": 0.7, "entrepreneurial": 0.9},
        "goal_alignment": {"high_salary": 0.8, "higher_studies": 0.3, "startup": 0.8, "government_job": 0.1, "research": 0.3, "remote_work": 0.7, "international": 0.7},
        "personality_tags": ["Strategic", "Communicative", "Empathetic", "Data-driven", "Leader"],
        "tools": ["Jira / Linear", "Figma (wireframing)", "Amplitude / Mixpanel", "Notion", "Miro", "SQL (analytics)"],
        "certifications": ["Google Project Management Certificate", "Product School PM Certification", "PMI-ACP Agile"],
        "learning_resources": {
            "courses": ["Product Management Fundamentals (Coursera)", "Reforge Growth Series", "Stanford's How to Start a Startup"],
            "books": ["Inspired – Marty Cagan", "The Lean Startup", "Hooked – Nir Eyal"],
            "platforms": ["Product Hunt", "Lenny's Newsletter", "Reforge"]
        },
        "key_skills": ["Product Roadmapping", "User Research", "Stakeholder Management", "Data Analysis", "Agile/Scrum", "Communication"],
        "entry_skills": ["Strong communication skills", "Basic SQL for analytics", "Understanding of agile methodology", "User empathy"],
        "suggested_projects": ["Build a product spec document for an app idea", "Run user interviews and create personas", "Create a product roadmap presentation", "A/B test analysis on a product feature"]
    },

    # ============================================================
    # 9. Business Analyst
    # ============================================================
    {
        "title": "Business Analyst",
        "category": "Business",
        "description": "Bridge business needs and technical solutions. Gather requirements, analyze processes, create documentation, and work with stakeholders to improve organizational efficiency.",
        "avg_salary_inr": 900000,
        "avg_salary_usd": 75000,
        "growth_rate": "Medium",
        "difficulty": "Medium",
        "interest_weights": {"technology": 0.5, "design": 0.2, "research": 0.5, "business": 0.9, "healthcare": 0.3, "finance": 0.5, "entrepreneurship": 0.4, "government": 0.4, "teaching": 0.3},
        "required_skills": {"python": 0, "sql": 2, "statistics": 2, "machine_learning": 0, "web_development": 0, "networking": 0, "cloud": 0, "excel": 3, "power_bi": 2, "communication": 3, "presentation": 3, "data_analysis": 3, "leadership": 2, "project_management": 2, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.7, "people_oriented": 0.8, "structured": 0.9, "visual": 0.4, "mathematical": 0.4, "creative": 0.4, "leadership": 0.6, "detail_oriented": 0.9, "collaborative": 0.9, "independent": 0.4, "fast_paced": 0.6, "research_oriented": 0.6, "communication": 1.0, "analytical": 0.8, "entrepreneurial": 0.4},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.3, "startup": 0.3, "government_job": 0.5, "research": 0.3, "remote_work": 0.6, "international": 0.5},
        "personality_tags": ["Organized", "Communicative", "Analytical", "Process-oriented"],
        "tools": ["Excel / Google Sheets", "Power BI", "SQL", "Jira / Confluence", "Visio / Lucidchart", "Tableau"],
        "certifications": ["IIBA CBAP", "PMI-PBA", "Microsoft Power BI Data Analyst"],
        "learning_resources": {
            "courses": ["Business Analysis Fundamentals (Udemy)", "Excel for Business Analytics", "SQL for Analytics (Mode Analytics)"],
            "books": ["Business Analysis Body of Knowledge (BABOK)", "Requirements Engineering – Karl Wiegers"],
            "platforms": ["Coursera", "LinkedIn Learning", "Udemy"]
        },
        "key_skills": ["Requirements Gathering", "Process Modeling", "Data Analysis", "Excel & Power BI", "Stakeholder Communication", "SQL"],
        "entry_skills": ["Excel proficiency", "Good communication skills", "Basic SQL", "Understanding of business processes"],
        "suggested_projects": ["Create a business requirements document (BRD)", "Build a Power BI dashboard for sales data", "Process flow mapping for a workflow", "SQL analysis report for an eCommerce dataset"]
    },

    # ============================================================
    # 10. Data Analyst
    # ============================================================
    {
        "title": "Data Analyst",
        "category": "Data & AI",
        "description": "Collect, clean, and analyze data to generate actionable business insights. Create dashboards, reports, and visualizations to support decision-making.",
        "avg_salary_inr": 800000,
        "avg_salary_usd": 65000,
        "growth_rate": "High",
        "difficulty": "Medium",
        "interest_weights": {"technology": 0.6, "design": 0.3, "research": 0.7, "business": 0.7, "healthcare": 0.4, "finance": 0.6, "entrepreneurship": 0.3, "government": 0.3, "teaching": 0.2},
        "required_skills": {"python": 2, "sql": 3, "statistics": 2, "machine_learning": 0, "web_development": 0, "networking": 0, "cloud": 1, "excel": 3, "power_bi": 3, "communication": 2, "presentation": 2, "data_analysis": 3, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 2},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.4, "structured": 0.8, "visual": 0.6, "mathematical": 0.7, "creative": 0.4, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.6, "independent": 0.6, "fast_paced": 0.5, "research_oriented": 0.7, "communication": 0.7, "analytical": 1.0, "entrepreneurial": 0.2},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.4, "startup": 0.3, "government_job": 0.4, "research": 0.5, "remote_work": 0.7, "international": 0.5},
        "personality_tags": ["Data-driven", "Detail-oriented", "Inquisitive", "Structured"],
        "tools": ["Excel", "Power BI", "Tableau", "SQL", "Python (Pandas)", "Google Analytics"],
        "certifications": ["Google Data Analytics Professional", "Microsoft Power BI Data Analyst Associate", "Tableau Desktop Specialist"],
        "learning_resources": {
            "courses": ["Google Data Analytics Certificate", "SQL for Data Analysis (Mode)", "Power BI Full Course (YouTube – Alex The Analyst)"],
            "books": ["Storytelling with Data – Cole Knaflic", "Data Smart – John Foreman"],
            "platforms": ["Kaggle", "DataCamp", "Mode Analytics"]
        },
        "key_skills": ["SQL", "Excel & Power BI", "Python (Pandas)", "Data Visualization", "Statistical Analysis", "Dashboard Building"],
        "entry_skills": ["Excel basics", "Basic SQL", "Familiarity with charts and graphs", "Analytical mindset"],
        "suggested_projects": ["Analyze and visualize COVID-19 dataset", "Build a sales dashboard in Power BI", "SQL analysis of a movie ratings database", "Create a Python EDA report on any public dataset"]
    },

    # ============================================================
    # 11. UX Designer
    # ============================================================
    {
        "title": "UX Designer",
        "category": "Design",
        "description": "Research user needs, create wireframes and prototypes, and design intuitive digital experiences. Conduct usability testing and iterate on designs based on feedback.",
        "avg_salary_inr": 900000,
        "avg_salary_usd": 80000,
        "growth_rate": "High",
        "difficulty": "Medium",
        "interest_weights": {"technology": 0.5, "design": 1.0, "research": 0.6, "business": 0.4, "healthcare": 0.3, "finance": 0.1, "entrepreneurship": 0.4, "government": 0.2, "teaching": 0.3},
        "required_skills": {"python": 0, "sql": 0, "statistics": 1, "machine_learning": 0, "web_development": 1, "networking": 0, "cloud": 0, "excel": 0, "power_bi": 0, "communication": 3, "presentation": 2, "data_analysis": 1, "leadership": 1, "project_management": 1, "design_tools": 3, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 0},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.9, "structured": 0.5, "visual": 1.0, "mathematical": 0.1, "creative": 1.0, "leadership": 0.4, "detail_oriented": 0.8, "collaborative": 0.9, "independent": 0.4, "fast_paced": 0.6, "research_oriented": 0.7, "communication": 0.9, "analytical": 0.5, "entrepreneurial": 0.4},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.2, "startup": 0.6, "government_job": 0.1, "research": 0.4, "remote_work": 0.8, "international": 0.7},
        "personality_tags": ["Creative", "Empathetic", "Visual thinker", "People-oriented"],
        "tools": ["Figma", "Adobe XD", "Sketch", "Miro", "InVision", "Maze (usability testing)"],
        "certifications": ["Google UX Design Certificate", "Nielsen Norman UX Certification", "Figma Professional"],
        "learning_resources": {
            "courses": ["Google UX Design Professional Certificate", "Design Thinking (IDEO/Coursera)", "Figma Tutorial (YouTube)"],
            "books": ["Don't Make Me Think – Steve Krug", "The Design of Everyday Things – Don Norman"],
            "platforms": ["Dribbble", "Behance", "UX Collective", "Maze"]
        },
        "key_skills": ["User Research", "Wireframing & Prototyping", "Figma", "Usability Testing", "Information Architecture", "Visual Design"],
        "entry_skills": ["Basic Figma skills", "Understanding of design principles", "Empathy and observation skills", "Basic HTML/CSS (helpful)"],
        "suggested_projects": ["Redesign a mobile app with UX improvements", "Conduct user interviews and create personas", "Build a Figma prototype for a food delivery app", "Usability test report for an existing website"]
    },

    # ============================================================
    # 12. Frontend / UI Developer
    # ============================================================
    {
        "title": "Frontend / UI Developer",
        "category": "Technology",
        "description": "Build responsive, accessible, and performant web interfaces using modern JavaScript frameworks. Translate designs into high-quality code.",
        "avg_salary_inr": 1000000,
        "avg_salary_usd": 85000,
        "growth_rate": "High",
        "difficulty": "Medium",
        "interest_weights": {"technology": 0.8, "design": 0.7, "research": 0.2, "business": 0.2, "healthcare": 0.1, "finance": 0.1, "entrepreneurship": 0.4, "government": 0.1, "teaching": 0.2},
        "required_skills": {"python": 0, "sql": 0, "statistics": 0, "machine_learning": 0, "web_development": 3, "networking": 0, "cloud": 1, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 0, "leadership": 1, "project_management": 1, "design_tools": 2, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.4, "structured": 0.6, "visual": 0.9, "mathematical": 0.3, "creative": 0.8, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.6, "independent": 0.6, "fast_paced": 0.7, "research_oriented": 0.3, "communication": 0.5, "analytical": 0.6, "entrepreneurial": 0.4},
        "goal_alignment": {"high_salary": 0.6, "higher_studies": 0.2, "startup": 0.6, "government_job": 0.1, "research": 0.1, "remote_work": 0.9, "international": 0.7},
        "personality_tags": ["Creative", "Detail-oriented", "Visual thinker", "Pixel-perfect"],
        "tools": ["React / Vue / Angular", "TypeScript", "Webpack / Vite", "Tailwind CSS", "Figma", "Chrome DevTools"],
        "certifications": ["Meta Front-End Developer Certificate", "FreeCodeCamp Responsive Web Design", "React Developer Certification"],
        "learning_resources": {
            "courses": ["The Odin Project (free)", "JavaScript: The Hard Parts", "Scrimba React"],
            "books": ["Eloquent JavaScript", "CSS Secrets – Lea Verou", "You Don't Know JS"],
            "platforms": ["freeCodeCamp", "Frontend Mentor", "CSS-Tricks"]
        },
        "key_skills": ["HTML/CSS", "JavaScript / TypeScript", "React or Vue", "Responsive Design", "CSS Animations", "Web Performance"],
        "entry_skills": ["HTML/CSS basics", "Basic JavaScript", "Understanding of design concepts"],
        "suggested_projects": ["Personal portfolio website", "Clone a popular website's UI", "Build a weather app with a public API", "Create a productivity app with React"]
    },

    # ============================================================
    # 13. Embedded Systems Engineer
    # ============================================================
    {
        "title": "Embedded Systems Engineer",
        "category": "Engineering",
        "description": "Design and program microcontrollers and embedded processors for hardware products. Work on firmware, real-time operating systems (RTOS), and low-level hardware interfaces.",
        "avg_salary_inr": 1000000,
        "avg_salary_usd": 80000,
        "growth_rate": "Medium",
        "difficulty": "High",
        "interest_weights": {"technology": 0.8, "design": 0.3, "research": 0.5, "business": 0.1, "healthcare": 0.3, "finance": 0.0, "entrepreneurship": 0.2, "government": 0.3, "teaching": 0.2},
        "required_skills": {"python": 1, "sql": 0, "statistics": 1, "machine_learning": 0, "web_development": 0, "networking": 1, "cloud": 0, "excel": 0, "power_bi": 0, "communication": 1, "presentation": 1, "data_analysis": 0, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 3, "mathematics": 3},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.2, "structured": 0.9, "visual": 0.3, "mathematical": 0.9, "creative": 0.5, "leadership": 0.3, "detail_oriented": 1.0, "collaborative": 0.5, "independent": 0.8, "fast_paced": 0.4, "research_oriented": 0.6, "communication": 0.3, "analytical": 0.9, "entrepreneurial": 0.2},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.5, "startup": 0.3, "government_job": 0.5, "research": 0.6, "remote_work": 0.3, "international": 0.5},
        "personality_tags": ["Methodical", "Technical", "Precision-focused", "Hardware-oriented"],
        "tools": ["C/C++", "Arduino / STM32", "RTOS (FreeRTOS)", "Oscilloscope/Logic Analyzer", "Keil IDE", "JTAG Debugger"],
        "certifications": ["ARM Cortex-M Certified", "Embedded Linux Developer", "IoT Fundamentals (Cisco)"],
        "learning_resources": {
            "courses": ["Embedded Systems – Coursera (University of Colorado)", "FreeRTOS Course", "Bare Metal Programming"],
            "books": ["Programming Embedded Systems – Michael Barr", "The C Programming Language – K&R"],
            "platforms": ["Arduino Project Hub", "Hackaday", "EEVblog"]
        },
        "key_skills": ["C/C++ Programming", "Microcontrollers (ARM, AVR)", "RTOS", "Digital Electronics", "Serial Protocols (SPI, I2C, UART)", "Debugging"],
        "entry_skills": ["C programming basics", "Basic electronics (Ohm's law, circuits)", "Arduino projects", "Digital logic"],
        "suggested_projects": ["Build an IoT temperature monitor", "Implement UART communication between MCUs", "RTOS-based task scheduler on STM32", "Motor control with PWM"]
    },

    # ============================================================
    # 14. Game Developer
    # ============================================================
    {
        "title": "Game Developer",
        "category": "Technology",
        "description": "Design and build interactive games for mobile, PC, or console platforms. Work on game mechanics, physics engines, graphics rendering, and user experience.",
        "avg_salary_inr": 800000,
        "avg_salary_usd": 70000,
        "growth_rate": "Medium",
        "difficulty": "Medium-High",
        "interest_weights": {"technology": 0.8, "design": 0.7, "research": 0.3, "business": 0.2, "healthcare": 0.0, "finance": 0.0, "entrepreneurship": 0.5, "government": 0.0, "teaching": 0.2},
        "required_skills": {"python": 1, "sql": 0, "statistics": 0, "machine_learning": 0, "web_development": 0, "networking": 1, "cloud": 0, "excel": 0, "power_bi": 0, "communication": 1, "presentation": 1, "data_analysis": 0, "leadership": 1, "project_management": 1, "design_tools": 2, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 2},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.4, "structured": 0.5, "visual": 0.9, "mathematical": 0.6, "creative": 1.0, "leadership": 0.4, "detail_oriented": 0.7, "collaborative": 0.7, "independent": 0.6, "fast_paced": 0.6, "research_oriented": 0.4, "communication": 0.4, "analytical": 0.6, "entrepreneurial": 0.5},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.2, "startup": 0.6, "government_job": 0.0, "research": 0.2, "remote_work": 0.7, "international": 0.6},
        "personality_tags": ["Creative", "Visual thinker", "Gaming enthusiast", "Persistent"],
        "tools": ["Unity (C#)", "Unreal Engine (C++)", "Blender (3D modeling)", "Git", "Photoshop / GIMP"],
        "certifications": ["Unity Certified Associate", "Unreal Engine Online Learning Certificates"],
        "learning_resources": {
            "courses": ["Unity Learn (free)", "Unreal Engine Beginner Course", "Game Dev.tv courses"],
            "books": ["Game Programming Patterns – Robert Nystrom (free online)", "3D Math Primer for Graphics and Game Development"],
            "platforms": ["Unity Asset Store", "itch.io", "GDC Vault"]
        },
        "key_skills": ["Unity / Unreal Engine", "C# or C++", "3D Math", "Physics Simulation", "Game Design Principles", "Asset Creation"],
        "entry_skills": ["Basic C# or Python", "Linear algebra (vectors, matrices)", "Familiarity with game design", "Creative mindset"],
        "suggested_projects": ["Build a 2D platformer in Unity", "Create a simple 3D FPS game", "Mobile endless runner game", "Multiplayer game with Photon SDK"]
    },

    # ============================================================
    # 15. Robotics Engineer
    # ============================================================
    {
        "title": "Robotics Engineer",
        "category": "Engineering",
        "description": "Design, build, and program robotic systems. Work on motion planning, computer vision, control systems, and hardware integration.",
        "avg_salary_inr": 1200000,
        "avg_salary_usd": 90000,
        "growth_rate": "High",
        "difficulty": "High",
        "interest_weights": {"technology": 0.9, "design": 0.4, "research": 0.8, "business": 0.1, "healthcare": 0.4, "finance": 0.0, "entrepreneurship": 0.3, "government": 0.3, "teaching": 0.3},
        "required_skills": {"python": 2, "sql": 0, "statistics": 2, "machine_learning": 2, "web_development": 0, "networking": 1, "cloud": 1, "excel": 0, "power_bi": 0, "communication": 1, "presentation": 1, "data_analysis": 1, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 2, "mathematics": 3},
        "work_style_weights": {"problem_solving": 1.0, "people_oriented": 0.2, "structured": 0.9, "visual": 0.5, "mathematical": 1.0, "creative": 0.6, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.5, "independent": 0.7, "fast_paced": 0.5, "research_oriented": 0.9, "communication": 0.3, "analytical": 1.0, "entrepreneurial": 0.3},
        "goal_alignment": {"high_salary": 0.6, "higher_studies": 0.8, "startup": 0.3, "government_job": 0.4, "research": 0.9, "remote_work": 0.4, "international": 0.7},
        "personality_tags": ["Highly technical", "Mathematically inclined", "Innovation-driven", "Methodical"],
        "tools": ["ROS (Robot Operating System)", "Python / C++", "OpenCV", "Gazebo (simulation)", "Arduino / Raspberry Pi", "MATLAB"],
        "certifications": ["ROS Developer Certificate", "Coursera Robotics Specialization (Penn)", "MATLAB Onramp"],
        "learning_resources": {
            "courses": ["Robotics Specialization (Coursera – Penn)", "Programming for Robotics – ROS (ETH Zurich)", "MIT OpenCourseWare Robotics"],
            "books": ["Introduction to Robotics – Craig", "Probabilistic Robotics – Thrun"],
            "platforms": ["The Construct (ROS platform)", "Hackaday", "IEEE Spectrum"]
        },
        "key_skills": ["ROS", "Python / C++", "Control Theory", "Computer Vision", "Kinematics", "Sensor Integration"],
        "entry_skills": ["Python basics", "Mathematics (linear algebra, calculus)", "Basic electronics", "Physics fundamentals"],
        "suggested_projects": ["Line-following robot with OpenCV", "ROS-based robot arm simulation", "Obstacle avoidance with ultrasonic sensors", "SLAM implementation in Gazebo"]
    },

    # ============================================================
    # 16. Network Engineer
    # ============================================================
    {
        "title": "Network Engineer",
        "category": "Infrastructure",
        "description": "Design, implement, and maintain computer networks. Configure routers, switches, firewalls, and ensure network reliability, performance, and security.",
        "avg_salary_inr": 900000,
        "avg_salary_usd": 75000,
        "growth_rate": "Medium",
        "difficulty": "Medium",
        "interest_weights": {"technology": 0.8, "design": 0.1, "research": 0.2, "business": 0.2, "healthcare": 0.1, "finance": 0.1, "entrepreneurship": 0.1, "government": 0.5, "teaching": 0.2},
        "required_skills": {"python": 1, "sql": 0, "statistics": 0, "machine_learning": 0, "web_development": 0, "networking": 3, "cloud": 2, "excel": 0, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 0, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 2, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.3, "structured": 0.9, "visual": 0.2, "mathematical": 0.3, "creative": 0.2, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.5, "independent": 0.7, "fast_paced": 0.6, "research_oriented": 0.3, "communication": 0.4, "analytical": 0.8, "entrepreneurial": 0.1},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.2, "startup": 0.1, "government_job": 0.6, "research": 0.2, "remote_work": 0.5, "international": 0.5},
        "personality_tags": ["Methodical", "Reliable", "Technical", "Systematic"],
        "tools": ["Cisco IOS", "Wireshark", "GNS3 / Packet Tracer", "Juniper", "pfSense", "SNMP tools"],
        "certifications": ["CCNA (Cisco Certified Network Associate)", "CompTIA Network+", "CCNP (advanced)"],
        "learning_resources": {
            "courses": ["CCNA 200-301 (Jeremy's IT Lab – free YouTube)", "CompTIA Network+ Course", "Cisco Networking Academy"],
            "books": ["Computer Networking: A Top-Down Approach – Kurose & Ross", "CCNA Study Guide – Todd Lammle"],
            "platforms": ["Cisco Packet Tracer", "GNS3", "TryHackMe (Networking rooms)"]
        },
        "key_skills": ["TCP/IP Protocols", "Routing & Switching", "Firewall Configuration", "Network Security", "VPN", "Troubleshooting"],
        "entry_skills": ["OSI model understanding", "Basic Linux", "IP addressing and subnetting", "Cisco Packet Tracer basics"],
        "suggested_projects": ["Configure OSPF routing in GNS3", "Set up a home lab with VLANs", "Build a pfSense firewall", "Network monitoring dashboard with PRTG"]
    },

    # ============================================================
    # 17. System Administrator
    # ============================================================
    {
        "title": "System Administrator",
        "category": "Infrastructure",
        "description": "Maintain and manage IT systems including servers, operating systems, and enterprise software. Ensure uptime, security, and smooth operation of organizational infrastructure.",
        "avg_salary_inr": 750000,
        "avg_salary_usd": 60000,
        "growth_rate": "Low",
        "difficulty": "Medium",
        "interest_weights": {"technology": 0.7, "design": 0.0, "research": 0.1, "business": 0.2, "healthcare": 0.2, "finance": 0.1, "entrepreneurship": 0.1, "government": 0.5, "teaching": 0.2},
        "required_skills": {"python": 1, "sql": 1, "statistics": 0, "machine_learning": 0, "web_development": 0, "networking": 2, "cloud": 2, "excel": 1, "power_bi": 0, "communication": 2, "presentation": 1, "data_analysis": 0, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 2, "embedded_systems": 0, "mathematics": 0},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.4, "structured": 0.9, "visual": 0.1, "mathematical": 0.2, "creative": 0.2, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.5, "independent": 0.7, "fast_paced": 0.6, "research_oriented": 0.2, "communication": 0.5, "analytical": 0.7, "entrepreneurial": 0.1},
        "goal_alignment": {"high_salary": 0.3, "higher_studies": 0.1, "startup": 0.1, "government_job": 0.7, "research": 0.1, "remote_work": 0.5, "international": 0.3},
        "personality_tags": ["Reliable", "Methodical", "Organised", "Service-oriented"],
        "tools": ["Linux / Windows Server", "Active Directory", "VMware / Hyper-V", "Bash / PowerShell", "Nagios / Zabbix"],
        "certifications": ["CompTIA A+", "CompTIA Server+", "RHCSA (Red Hat)", "Microsoft MCSA"],
        "learning_resources": {
            "courses": ["Linux Essentials (LPI)", "Red Hat System Administration", "Windows Server Administration (Microsoft Learn)"],
            "books": ["UNIX and Linux System Administration Handbook", "Windows Server 2022 Administration"],
            "platforms": ["Linux Academy", "Microsoft Learn", "CBT Nuggets"]
        },
        "key_skills": ["Linux & Windows Server", "Active Directory", "Virtualization", "Backup & Recovery", "Shell Scripting", "Monitoring"],
        "entry_skills": ["Linux command line", "Basic networking", "Windows Server basics", "Scripting fundamentals"],
        "suggested_projects": ["Set up a home lab with VirtualBox VMs", "Configure Active Directory domain", "Automate backup with shell scripts", "Deploy monitoring with Nagios"]
    },

    # ============================================================
    # 18. Technical Writer
    # ============================================================
    {
        "title": "Technical Writer",
        "category": "Communication",
        "description": "Create clear, accurate documentation for software, APIs, and hardware products. Write user guides, API references, tutorials, and developer documentation.",
        "avg_salary_inr": 700000,
        "avg_salary_usd": 65000,
        "growth_rate": "Medium",
        "difficulty": "Low-Medium",
        "interest_weights": {"technology": 0.5, "design": 0.4, "research": 0.5, "business": 0.3, "healthcare": 0.3, "finance": 0.1, "entrepreneurship": 0.2, "government": 0.3, "teaching": 0.8},
        "required_skills": {"python": 0, "sql": 0, "statistics": 0, "machine_learning": 0, "web_development": 1, "networking": 0, "cloud": 0, "excel": 1, "power_bi": 0, "communication": 3, "presentation": 2, "data_analysis": 0, "leadership": 1, "project_management": 1, "design_tools": 1, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 0},
        "work_style_weights": {"problem_solving": 0.5, "people_oriented": 0.6, "structured": 0.9, "visual": 0.5, "mathematical": 0.1, "creative": 0.7, "leadership": 0.2, "detail_oriented": 1.0, "collaborative": 0.7, "independent": 0.7, "fast_paced": 0.4, "research_oriented": 0.7, "communication": 1.0, "analytical": 0.5, "entrepreneurial": 0.2},
        "goal_alignment": {"high_salary": 0.3, "higher_studies": 0.2, "startup": 0.3, "government_job": 0.3, "research": 0.4, "remote_work": 0.9, "international": 0.6},
        "personality_tags": ["Clear communicator", "Detail-oriented", "Empathetic", "Organised"],
        "tools": ["Markdown / Docs-as-Code", "Confluence / Notion", "GitHub", "MkDocs / Sphinx", "Postman (API docs)", "Figma (diagrams)"],
        "certifications": ["Technical Writing Certificate (Google)", "STC Associate Fellow", "Write the Docs community courses"],
        "learning_resources": {
            "courses": ["Google Technical Writing Courses (free)", "Technical Writing 101 (Udemy)", "Docs-as-Code Fundamentals"],
            "books": ["Docs for Developers – Jared Bhatti", "The Elements of Style – Strunk & White"],
            "platforms": ["Write the Docs", "Readme.io", "GitBook"]
        },
        "key_skills": ["Technical Writing", "Markdown / DITA / ReStructuredText", "API Documentation", "Information Architecture", "Git", "Audience Analysis"],
        "entry_skills": ["Excellent writing skills in English", "Basic understanding of software", "Ability to explain complex concepts simply", "Attention to detail"],
        "suggested_projects": ["Write API documentation for a public REST API", "Document an open-source project", "Create a product user guide with screenshots", "Write a developer tutorial for a library you use"]
    },

    # ============================================================
    # 19. Digital Marketing Analyst
    # ============================================================
    {
        "title": "Digital Marketing Analyst",
        "category": "Business",
        "description": "Analyze marketing campaign performance, audience behavior, and conversion funnels. Use data to optimize ad spend, SEO/SEM strategies, and content performance.",
        "avg_salary_inr": 700000,
        "avg_salary_usd": 60000,
        "growth_rate": "Medium",
        "difficulty": "Low-Medium",
        "interest_weights": {"technology": 0.5, "design": 0.4, "research": 0.5, "business": 0.9, "healthcare": 0.1, "finance": 0.4, "entrepreneurship": 0.7, "government": 0.1, "teaching": 0.3},
        "required_skills": {"python": 0, "sql": 1, "statistics": 1, "machine_learning": 0, "web_development": 0, "networking": 0, "cloud": 0, "excel": 2, "power_bi": 2, "communication": 3, "presentation": 3, "data_analysis": 2, "leadership": 1, "project_management": 1, "design_tools": 1, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.6, "people_oriented": 0.7, "structured": 0.6, "visual": 0.7, "mathematical": 0.3, "creative": 0.8, "leadership": 0.4, "detail_oriented": 0.6, "collaborative": 0.7, "independent": 0.5, "fast_paced": 0.8, "research_oriented": 0.5, "communication": 0.9, "analytical": 0.7, "entrepreneurial": 0.7},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.1, "startup": 0.7, "government_job": 0.0, "research": 0.2, "remote_work": 0.8, "international": 0.6},
        "personality_tags": ["Creative", "Data-driven", "Strategic", "Communicative"],
        "tools": ["Google Analytics 4", "Google Ads / Meta Ads Manager", "SEMrush / Ahrefs", "HubSpot / Mailchimp", "Power BI", "Canva"],
        "certifications": ["Google Analytics Certification", "HubSpot Content Marketing", "Meta Blueprint Certification", "Google Ads Search Certification"],
        "learning_resources": {
            "courses": ["Google Digital Garage (free)", "HubSpot Academy (free)", "SEMrush Academy (free)"],
            "books": ["Contagious – Jonah Berger", "This Is Marketing – Seth Godin"],
            "platforms": ["Google Analytics Demo Account", "HubSpot", "Neil Patel Blog"]
        },
        "key_skills": ["Google Analytics", "SEO/SEM", "Paid Advertising", "Email Marketing", "A/B Testing", "Content Strategy"],
        "entry_skills": ["Basic Excel / Google Sheets", "Google Analytics account setup", "Understanding of social media platforms", "Content writing basics"],
        "suggested_projects": ["SEO audit for a local business", "Google Ads campaign analysis", "Email marketing sequence design", "Social media performance dashboard in Power BI"]
    },

    # ============================================================
    # 20. Financial Analyst
    # ============================================================
    {
        "title": "Financial Analyst",
        "category": "Finance",
        "description": "Analyze financial data, build models, and provide investment or business recommendations. Work on budgeting, forecasting, valuation, and risk assessment.",
        "avg_salary_inr": 900000,
        "avg_salary_usd": 78000,
        "growth_rate": "Medium",
        "difficulty": "Medium-High",
        "interest_weights": {"technology": 0.3, "design": 0.1, "research": 0.6, "business": 0.8, "healthcare": 0.1, "finance": 1.0, "entrepreneurship": 0.4, "government": 0.3, "teaching": 0.2},
        "required_skills": {"python": 1, "sql": 2, "statistics": 3, "machine_learning": 0, "web_development": 0, "networking": 0, "cloud": 0, "excel": 3, "power_bi": 2, "communication": 2, "presentation": 3, "data_analysis": 3, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 3},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.4, "structured": 0.9, "visual": 0.4, "mathematical": 0.9, "creative": 0.3, "leadership": 0.4, "detail_oriented": 1.0, "collaborative": 0.5, "independent": 0.7, "fast_paced": 0.6, "research_oriented": 0.7, "communication": 0.7, "analytical": 1.0, "entrepreneurial": 0.4},
        "goal_alignment": {"high_salary": 0.9, "higher_studies": 0.5, "startup": 0.3, "government_job": 0.3, "research": 0.4, "remote_work": 0.5, "international": 0.7},
        "personality_tags": ["Quantitative", "Detail-oriented", "Risk-aware", "Structured"],
        "tools": ["Excel (Advanced: VBA, Power Query)", "Bloomberg Terminal", "Power BI", "Python (yfinance, pandas)", "SQL", "Tableau"],
        "certifications": ["CFA (Chartered Financial Analyst)", "ACCA", "FRM (Financial Risk Manager)", "CFP"],
        "learning_resources": {
            "courses": ["Financial Markets (Yale, Coursera)", "Excel for Finance (Udemy)", "CFA Level 1 Prep"],
            "books": ["Financial Modeling – Simon Benninga", "Security Analysis – Graham & Dodd", "The Intelligent Investor"],
            "platforms": ["Investopedia", "Wall Street Mojo", "CFI (Corporate Finance Institute)"]
        },
        "key_skills": ["Financial Modeling", "DCF Valuation", "Excel (Advanced)", "Statistics", "Financial Reporting", "Risk Analysis"],
        "entry_skills": ["Advanced Excel", "Basic accounting concepts", "Statistics", "Understanding of financial statements"],
        "suggested_projects": ["Build a DCF model for a public company", "Stock screening tool in Python", "Financial dashboard in Power BI", "Budget vs actuals variance analysis"]
    },

    # ============================================================
    # 21. Research Scientist
    # ============================================================
    {
        "title": "Research Scientist",
        "category": "Research",
        "description": "Conduct original research to advance knowledge in a scientific or technical domain. Publish papers, apply for grants, and collaborate with academia and industry.",
        "avg_salary_inr": 1100000,
        "avg_salary_usd": 90000,
        "growth_rate": "Medium",
        "difficulty": "High",
        "interest_weights": {"technology": 0.6, "design": 0.1, "research": 1.0, "business": 0.2, "healthcare": 0.5, "finance": 0.1, "entrepreneurship": 0.1, "government": 0.3, "teaching": 0.6},
        "required_skills": {"python": 2, "sql": 1, "statistics": 3, "machine_learning": 2, "web_development": 0, "networking": 0, "cloud": 1, "excel": 1, "power_bi": 0, "communication": 2, "presentation": 2, "data_analysis": 3, "leadership": 1, "project_management": 2, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 3},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.3, "structured": 0.6, "visual": 0.3, "mathematical": 0.9, "creative": 0.7, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.5, "independent": 0.9, "fast_paced": 0.3, "research_oriented": 1.0, "communication": 0.6, "analytical": 1.0, "entrepreneurial": 0.2},
        "goal_alignment": {"high_salary": 0.4, "higher_studies": 1.0, "startup": 0.1, "government_job": 0.4, "research": 1.0, "remote_work": 0.5, "international": 0.7},
        "personality_tags": ["Deeply curious", "Independent thinker", "Methodical", "Long-term focused"],
        "tools": ["Python (SciPy, NumPy)", "R / MATLAB", "LaTeX", "Jupyter", "HPC Clusters", "Overleaf"],
        "certifications": ["PhD (most common path)", "Postdoctoral Research", "IEEE / ACM Membership"],
        "learning_resources": {
            "courses": ["MIT OpenCourseWare", "arXiv preprints", "Research Methods MOOC (Coursera)"],
            "books": ["Research Methodology – Kothari", "The Chicago Guide to Writing About Multivariate Analysis"],
            "platforms": ["Google Scholar", "Semantic Scholar", "ResearchGate"]
        },
        "key_skills": ["Research Methodology", "Statistical Analysis", "Academic Writing", "Data Analysis", "Literature Review", "Scientific Communication"],
        "entry_skills": ["Strong mathematics foundation", "Python or R basics", "Academic writing", "Critical thinking"],
        "suggested_projects": ["Reproduce a research paper's results", "Write a literature review on an ML topic", "Design and run a survey study", "Contribute to an open research dataset"]
    },

    # ============================================================
    # 22. Entrepreneur / Founder
    # ============================================================
    {
        "title": "Entrepreneur / Founder",
        "category": "Business",
        "description": "Identify market opportunities, build products, assemble teams, and scale businesses. Requires wearing multiple hats: strategy, sales, product, and leadership.",
        "avg_salary_inr": 0,
        "avg_salary_usd": 0,
        "growth_rate": "Very High",
        "difficulty": "High",
        "interest_weights": {"technology": 0.5, "design": 0.4, "research": 0.3, "business": 1.0, "healthcare": 0.2, "finance": 0.5, "entrepreneurship": 1.0, "government": 0.1, "teaching": 0.3},
        "required_skills": {"python": 0, "sql": 0, "statistics": 1, "machine_learning": 0, "web_development": 1, "networking": 0, "cloud": 0, "excel": 1, "power_bi": 0, "communication": 3, "presentation": 3, "data_analysis": 2, "leadership": 3, "project_management": 3, "design_tools": 1, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 1},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.8, "structured": 0.4, "visual": 0.5, "mathematical": 0.3, "creative": 0.9, "leadership": 1.0, "detail_oriented": 0.4, "collaborative": 0.7, "independent": 0.8, "fast_paced": 1.0, "research_oriented": 0.4, "communication": 1.0, "analytical": 0.7, "entrepreneurial": 1.0},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.1, "startup": 1.0, "government_job": 0.0, "research": 0.1, "remote_work": 0.7, "international": 0.8},
        "personality_tags": ["Risk-taking", "Visionary", "Leadership-oriented", "Resilient", "Self-driven"],
        "tools": ["Notion / Trello", "Pitch / Canva (fundraising)", "Slack", "Stripe / Razorpay", "Lean Canvas", "Hubspot CRM"],
        "certifications": ["Y Combinator Startup School (free)", "Google for Startups", "Founder Institute"],
        "learning_resources": {
            "courses": ["Y Combinator Startup School (free online)", "How to Start a Startup – Stanford (YouTube)", "Lean Startup Methodology"],
            "books": ["Zero to One – Peter Thiel", "The Lean Startup – Eric Ries", "Blitzscaling – Reid Hoffman"],
            "platforms": ["Product Hunt", "AngelList", "Hacker News"]
        },
        "key_skills": ["Leadership", "Product Thinking", "Sales & Fundraising", "Team Building", "Strategic Thinking", "Customer Discovery"],
        "entry_skills": ["Strong communication", "Problem identification mindset", "Basic business model understanding", "Resilience and grit"],
        "suggested_projects": ["Build and launch an MVP in 30 days", "Conduct 20 customer discovery interviews", "Create a pitch deck for a startup idea", "Launch a micro-SaaS product"]
    },

    # ============================================================
    # 23. Management Consultant
    # ============================================================
    {
        "title": "Management Consultant",
        "category": "Business",
        "description": "Help organizations solve business problems, improve performance, and implement strategic changes. Work across industries on projects spanning operations, strategy, finance, and technology.",
        "avg_salary_inr": 1500000,
        "avg_salary_usd": 110000,
        "growth_rate": "Medium",
        "difficulty": "High",
        "interest_weights": {"technology": 0.4, "design": 0.2, "research": 0.5, "business": 1.0, "healthcare": 0.3, "finance": 0.6, "entrepreneurship": 0.5, "government": 0.4, "teaching": 0.3},
        "required_skills": {"python": 0, "sql": 1, "statistics": 2, "machine_learning": 0, "web_development": 0, "networking": 0, "cloud": 0, "excel": 3, "power_bi": 1, "communication": 3, "presentation": 3, "data_analysis": 2, "leadership": 2, "project_management": 3, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 2},
        "work_style_weights": {"problem_solving": 0.9, "people_oriented": 0.8, "structured": 0.8, "visual": 0.5, "mathematical": 0.5, "creative": 0.5, "leadership": 0.8, "detail_oriented": 0.7, "collaborative": 0.8, "independent": 0.5, "fast_paced": 0.9, "research_oriented": 0.7, "communication": 1.0, "analytical": 0.9, "entrepreneurial": 0.5},
        "goal_alignment": {"high_salary": 0.9, "higher_studies": 0.4, "startup": 0.4, "government_job": 0.2, "research": 0.3, "remote_work": 0.4, "international": 0.9},
        "personality_tags": ["Strategic", "High-pressure performer", "Analytical", "Communicative"],
        "tools": ["Excel (Advanced)", "PowerPoint / Google Slides", "SQL", "Miro (strategy frameworks)", "Tableau"],
        "certifications": ["MBA (McKinsey/BCG/Bain standard)", "PMP", "Six Sigma Green Belt"],
        "learning_resources": {
            "courses": ["Business Foundations (Wharton, Coursera)", "McKinsey Problem Solving (free online)", "Management Consulting Crash Course"],
            "books": ["The McKinsey Way", "Case In Point – Marc Cosentino", "Thinking, Fast and Slow"],
            "platforms": ["PrepLounge", "Victor Cheng Case Interview", "Glassdoor (case study examples)"]
        },
        "key_skills": ["Structured Problem Solving", "Excel Modeling", "Presentation Skills", "Client Management", "Strategy Frameworks", "Project Management"],
        "entry_skills": ["Strong analytical thinking", "Advanced Excel", "Communication and storytelling", "Business fundamentals"],
        "suggested_projects": ["Case study write-up (McKinsey format)", "Financial model for a business problem", "Industry analysis report", "Present a strategic recommendation"]
    },

    # ============================================================
    # 24. Professor / Educator
    # ============================================================
    {
        "title": "Professor / Educator",
        "category": "Education",
        "description": "Teach students at university or college level, conduct research, publish papers, and mentor the next generation of professionals in a specialized field.",
        "avg_salary_inr": 800000,
        "avg_salary_usd": 70000,
        "growth_rate": "Low",
        "difficulty": "High",
        "interest_weights": {"technology": 0.4, "design": 0.2, "research": 0.9, "business": 0.2, "healthcare": 0.3, "finance": 0.1, "entrepreneurship": 0.1, "government": 0.4, "teaching": 1.0},
        "required_skills": {"python": 1, "sql": 0, "statistics": 2, "machine_learning": 0, "web_development": 0, "networking": 0, "cloud": 0, "excel": 1, "power_bi": 0, "communication": 3, "presentation": 3, "data_analysis": 2, "leadership": 2, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 3},
        "work_style_weights": {"problem_solving": 0.6, "people_oriented": 0.9, "structured": 0.7, "visual": 0.4, "mathematical": 0.6, "creative": 0.6, "leadership": 0.6, "detail_oriented": 0.7, "collaborative": 0.6, "independent": 0.7, "fast_paced": 0.3, "research_oriented": 0.9, "communication": 1.0, "analytical": 0.7, "entrepreneurial": 0.1},
        "goal_alignment": {"high_salary": 0.2, "higher_studies": 1.0, "startup": 0.0, "government_job": 0.8, "research": 0.9, "remote_work": 0.4, "international": 0.5},
        "personality_tags": ["Patient", "Knowledge-sharer", "Research-driven", "Mentorship-focused"],
        "tools": ["LaTeX", "MATLAB / R / Python", "Moodle / Canvas (LMS)", "Zoom / Google Meet", "Google Scholar"],
        "certifications": ["PhD (required for research/university positions)", "NET/SET (India)", "Teaching Excellence certification"],
        "learning_resources": {
            "courses": ["PhD programs", "Teaching & Learning in Higher Ed (NPTEL)", "Pedagogy courses"],
            "books": ["The Art of Teaching – Jay Parini", "Make It Stick – Brown et al.", "Teaching with Your Mouth Shut – Donald Finkel"],
            "platforms": ["Google Scholar", "NPTEL", "Academia.edu"]
        },
        "key_skills": ["Subject Matter Expertise", "Pedagogy", "Research & Publication", "Curriculum Design", "Mentoring", "Academic Writing"],
        "entry_skills": ["Master's degree minimum", "Strong subject knowledge", "Communication skills", "Patience and empathy"],
        "suggested_projects": ["Write a conference paper draft", "Create an online course module", "Design a course curriculum", "Review and summarize 5 research papers in your domain"]
    },

    # ============================================================
    # 25. Healthcare Data Analyst
    # ============================================================
    {
        "title": "Healthcare Data Analyst",
        "category": "Healthcare",
        "description": "Analyze healthcare data — patient outcomes, clinical trials, hospital operations, and insurance claims — to improve care quality and operational efficiency.",
        "avg_salary_inr": 900000,
        "avg_salary_usd": 75000,
        "growth_rate": "High",
        "difficulty": "Medium",
        "interest_weights": {"technology": 0.5, "design": 0.1, "research": 0.7, "business": 0.4, "healthcare": 1.0, "finance": 0.2, "entrepreneurship": 0.1, "government": 0.4, "teaching": 0.2},
        "required_skills": {"python": 2, "sql": 3, "statistics": 3, "machine_learning": 1, "web_development": 0, "networking": 0, "cloud": 1, "excel": 3, "power_bi": 2, "communication": 2, "presentation": 2, "data_analysis": 3, "leadership": 1, "project_management": 1, "design_tools": 0, "cybersecurity": 0, "embedded_systems": 0, "mathematics": 2},
        "work_style_weights": {"problem_solving": 0.8, "people_oriented": 0.5, "structured": 0.9, "visual": 0.5, "mathematical": 0.8, "creative": 0.3, "leadership": 0.3, "detail_oriented": 0.9, "collaborative": 0.6, "independent": 0.6, "fast_paced": 0.5, "research_oriented": 0.8, "communication": 0.7, "analytical": 1.0, "entrepreneurial": 0.1},
        "goal_alignment": {"high_salary": 0.5, "higher_studies": 0.5, "startup": 0.1, "government_job": 0.5, "research": 0.7, "remote_work": 0.6, "international": 0.5},
        "personality_tags": ["Detail-oriented", "Empathetic", "Analytical", "Mission-driven"],
        "tools": ["SQL (PostgreSQL)", "Python (Pandas, SciPy)", "Excel / Power BI", "SPSS / SAS", "R (clinical data)", "Tableau"],
        "certifications": ["CPHA (Certified Professional in Health Analytics)", "SAS Base Programming", "Google Data Analytics", "HL7 FHIR Certification"],
        "learning_resources": {
            "courses": ["Healthcare Data Analytics (Coursera)", "Clinical Data Management (edX)", "SQL for Healthcare Analysts"],
            "books": ["Healthcare Analytics: From Data to Knowledge to Healthcare Improvement", "An Introduction to Clinical Research"],
            "platforms": ["MIMIC-III dataset (MIT)", "Kaggle Healthcare datasets", "HIMSS"]
        },
        "key_skills": ["SQL", "Healthcare Data Standards (HL7, FHIR)", "Statistics", "Excel & Power BI", "Python", "Data Governance"],
        "entry_skills": ["SQL basics", "Excel proficiency", "Statistics fundamentals", "Interest in healthcare domain"],
        "suggested_projects": ["Analyze MIMIC-III patient data", "Hospital readmission prediction model", "Clinical dashboard in Power BI", "Health survey data analysis with Python"]
    },
]
