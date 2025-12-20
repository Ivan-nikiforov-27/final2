
import pytest
import requests
import os
from dotenv import load_dotenv

load_dotenv()

@pytest.mark.api
def test_get_film_by_id_success(api_base_url, api_key):
    """Проверяем успешное получение фильма по ID."""
    response = requests.get(f"{api_base_url}/326", headers={"x-api-key": api_key})
    assert response.status_code == 200 # Проверяем, что статус код 200 (OK)
    assert "kinopoiskId" in response.json() # Проверяем наличие поля kinopoiskId в ответе

@pytest.mark.api
def test_get_similars_success(api_base_url, api_key):
    """Проверяем успешное получение списка похожих фильмов."""
    response = requests.get(f"{api_base_url}/535341/similars", headers={"x-api-key": api_key})
    assert response.status_code == 200

@pytest.mark.api
def test_get_film_videos_success(api_base_url, api_key):
    """Проверяем успешное получение видеоматериалов по фильму."""
    response = requests.get(f"{api_base_url}/326/videos", headers={"x-api-key": api_key})
    assert response.status_code == 200

@pytest.mark.api
def test_get_film_images_success(api_base_url, api_key):
    """Проверяем успешное получение изображений к фильму."""
    response = requests.get(f"{api_base_url}/41520/images", headers={"x-api-key": api_key})
    assert response.status_code == 200

@pytest.mark.api
def test_api_key_data_success(api_base_url, api_key):
    """Проверяем успешность получения данных по API ключу."""
    response = requests.get(f"https://kinopoiskapiunofficial.tech/api/v1/api_keys/{api_key}", headers={"x-api-key": api_key})
    assert response.status_code == 200

@pytest.mark.api
def test_get_film_without_api_key_fail(api_base_url):
    """Проверяем, что без API ключа запрос возвращает ошибку."""
    response = requests.get(f"{api_base_url}/326")
    assert response.status_code == 401 # Ожидаем ошибку авторизации

@pytest.mark.api
def test_get_film_invalid_id_fail(api_base_url, api_key, invalid_film_id):
    """Проверяем, что при запросе с неправильным ID возвращается ошибка."""
    response = requests.get(f"{api_base_url}/{invalid_film_id}", headers={"x-api-key": api_key})
    assert response.status_code == 404 # Ожидаем ошибку "не найдено"

@pytest.mark.api
def test_get_film_no_id_provided_fail(api_base_url, api_key):
    """Проверяем, что при запросе без ID  возвращается ошибка."""
    response = requests.get(f"{api_base_url}/", headers={"x-api-key": api_key})
    assert response.status_code == 404

@pytest.mark.api
def test_get_film_wrong_method_fail(api_base_url, api_key):
    """Проверяем, что при использовании неправильного HTTP метода возвращается ошибка."""
    response = requests.put(f"{api_base_url}/326", headers={"x-api-key": api_key})
    assert response.status_code == 405 # Ожидаем ошибку "метод не разрешен"

@pytest.mark.api
def test_get_film_invalid_chars_fail(api_base_url, api_key):
    """Проверяем, что запрос с недопустимыми символами в ID возвращает ошибку."""
    response = requests.get(f"{api_base_url}/!%22%E2%84%96%%3B%3B", headers={"x-api-key": api_key})
    assert response.status_code == 404
