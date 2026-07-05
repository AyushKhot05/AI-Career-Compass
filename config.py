import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.environ.get('FLASK_SECRET_KEY')
    DATABASE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'career_compass_v2.db')
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
    GEMINI_MODEL = os.environ.get('GEMINI_MODEL', 'gemini-2.0-flash')
    RATELIMIT_DEFAULT = '200 per day;50 per hour'
    RATELIMIT_AUTH = '10 per minute'
    TESTING = False
    WTF_CSRF_ENABLED = False
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'

class DevelopmentConfig(Config):
    DEBUG = True
    SECRET_KEY = Config.SECRET_KEY or 'dev-only-change-me'

class ProductionConfig(Config):
    DEBUG = False
    SECRET_KEY = Config.SECRET_KEY
    SESSION_COOKIE_SECURE = True

    @classmethod
    def init_app(cls, app):
        if not app.config.get('SECRET_KEY'):
            raise RuntimeError('SECRET_KEY must be set in production.')

class TestingConfig(Config):
    TESTING = True
    DEBUG = False
    SECRET_KEY = 'test-secret'
    DATABASE_PATH = os.environ.get(
        'TEST_DATABASE_PATH',
        os.path.join(os.path.dirname(os.path.abspath(__file__)), 'test_career_compass.db')
    )
    RATELIMIT_ENABLED = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
