import os
import tempfile
import unittest


class CareerCompassWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.db_file = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.db_file.close()
        os.environ['TEST_DATABASE_PATH'] = self.db_file.name

        from app import create_app

        self.app = create_app('testing')
        self.client = self.app.test_client()

    def tearDown(self):
        try:
            os.unlink(self.db_file.name)
        except OSError:
            pass

    def register_and_login(self):
        register_response = self.client.post('/auth/register', data={
            'username': 'student',
            'email': 'student@example.com',
            'password': 'Password123',
            'confirm_password': 'Password123',
        }, follow_redirects=True)
        self.assertEqual(register_response.status_code, 200)

        login_response = self.client.post('/auth/login', data={
            'username': 'student',
            'password': 'Password123',
        }, follow_redirects=True)
        self.assertEqual(login_response.status_code, 200)

    def complete_assessment(self):
        from app.assessment.stages import STAGES

        start_response = self.client.get('/assessment/start')
        self.assertEqual(start_response.status_code, 302)

        stage1 = self.client.post('/assessment/stage/1', data={
            'education_level': "Bachelor's Degree (Pursuing)",
            'degree_field': 'Computer Science',
            'current_year': '3rd Year',
            'gpa': '8.7 / 10',
            'existing_skills': 'Python, SQL',
            'certifications': 'None',
            'projects_count': '3-5',
        })
        self.assertEqual(stage1.status_code, 302)

        stage2_data = {domain['key']: '5' for domain in STAGES[1]['domains']}
        stage2 = self.client.post('/assessment/stage/2', data=stage2_data)
        self.assertEqual(stage2.status_code, 302)

        stage3_data = {statement['key']: '4' for statement in STAGES[2]['statements']}
        stage3 = self.client.post('/assessment/stage/3', data=stage3_data)
        self.assertEqual(stage3.status_code, 302)

        stage4_data = {skill['key']: '2' for skill in STAGES[3]['skills']}
        stage4 = self.client.post('/assessment/stage/4', data=stage4_data)
        self.assertEqual(stage4.status_code, 302)

        stage5 = self.client.post('/assessment/stage/5', data={
            'salary_priority': '5',
            'higher_studies': 'no',
            'startup_interest': 'yes',
            'government_job': 'no',
            'research_interest': 'yes',
            'remote_preference': '5',
            'international': 'yes',
            'preferred_industries': ['Technology', 'Startups'],
            'timeline': '6-12 months',
        }, follow_redirects=True)
        self.assertEqual(stage5.status_code, 200)

    def test_full_workflow_generates_results_dashboard_save_and_pdf(self):
        self.register_and_login()
        self.complete_assessment()

        dashboard_response = self.client.get('/dashboard')
        self.assertEqual(dashboard_response.status_code, 200)
        self.assertIn(b'Latest Career Recommendations', dashboard_response.data)

        with self.app.app_context():
            from app.utils.db import get_db
            db = get_db()
            assessment = db.execute(
                "SELECT id FROM assessments WHERE status='completed' LIMIT 1"
            ).fetchone()
            self.assertIsNotNone(assessment)
            assessment_id = assessment['id']
            rec_count = db.execute(
                'SELECT COUNT(*) FROM recommendations WHERE assessment_id=?',
                (assessment_id,)
            ).fetchone()[0]
            self.assertEqual(rec_count, 5)

        results_response = self.client.get(f'/results/{assessment_id}')
        self.assertEqual(results_response.status_code, 200)
        self.assertIn(b'All Recommendations', results_response.data)

        pdf_response = self.client.get(f'/results/{assessment_id}/pdf')
        self.assertEqual(pdf_response.status_code, 200)
        self.assertIn(b'Career Recommendation Report', pdf_response.data)

        save_response = self.client.post('/careers/save/1')
        self.assertEqual(save_response.status_code, 200)
        self.assertEqual(save_response.get_json()['status'], 'saved')

    def test_scoring_engine_is_deterministic(self):
        from app.engine.scorer import compute_recommendations

        career = {
            'title': 'Software Engineer',
            'interest_weights': {'technology': 1.0},
            'required_skills': {'python': 2},
            'work_style_weights': {'analytical': 1.0},
            'goal_alignment': {'remote_work': 1.0},
        }
        responses = {
            1: {'education_level': 'Bachelor', 'gpa': '8.5', 'projects_count': '3-5'},
            2: {'technology': 5},
            3: {'analytical': 5},
            4: {'python': 2},
            5: {'remote_preference': 5},
        }

        first = compute_recommendations(responses, [career])
        second = compute_recommendations(responses, [career])
        self.assertEqual(first, second)
        self.assertEqual(first[0][1]['confidence'], 'High')


if __name__ == '__main__':
    unittest.main()
