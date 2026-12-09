import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),
'..')))

from app import app
def test_home_page():
    # Создаем тестовый клиент Flask
    tester = app.test_client()
    response = tester.get('/', content_type='text/html')
    # Проверяем, что страница вернула код 200 (ОК)
    assert response.status_code == 200
    # Проверяем, что в ответе есть наше приветствие
    assert b"Hello DevOps!" in response.data