import pytest
import allure
from pages.main_page import MainPage
from pages.player_page import PlayerPage


@allure.feature("UI тесты")
class TestUI:

    @allure.story("Поиск")
    @allure.title("Поиск фильма по точному названию")
    @pytest.mark.ui
    @pytest.mark.smoke
    def test_search_by_exact_name(self, driver):
        with allure.step("Открыть главную страницу"):
            main_page = MainPage(driver)
        with allure.step("Ввести 'Аватар' в поиск и выполнить поиск"):
            search_page = main_page.search("Аватар")
        with allure.step("Проверить, что есть результаты"):
            assert search_page.has_results(), "Результаты поиска не найдены"

    @allure.story("Поиск")
    @allure.title("Поиск по части названия")
    @pytest.mark.ui
    def test_search_by_partial_name(self, driver):
        with allure.step("Открыть главную страницу и выполнить поиск по 'Ава'"):
            search_page = MainPage(driver).search("Ава")
        with allure.step("Проверить, что найдены фильмы"):
            assert search_page.has_results(), "Результаты поиска не найдены"

    @allure.story("Поиск")
    @allure.title("Поиск по несуществующему названию")
    @pytest.mark.ui
    def test_search_by_nonexistent_name(self, driver):
        with allure.step("Выполнить поиск по 'какиетононесуществующиесимволы'"):
            search_page = MainPage(driver).search("какиетононесуществующиесимволы")
        with allure.step("Проверить, что сообщение 'Ничего не найдено' отображается"):
            # Проверяем, что результаты отсутствуют
            has_results = search_page.has_results()
            no_results_msg = search_page.is_no_results_message_displayed()
            # Должно быть ИЛИ нет результатов, ИЛИ есть сообщение об отсутствии
            assert not has_results or no_results_msg, "Ожидалось отсутствие результатов или сообщение об отсутствии"

    @allure.story("Страница фильма")
    @allure.title("Открытие страницы фильма и проверка данных")
    @pytest.mark.ui
    def test_film_page_data(self, driver):
        with allure.step("Найти фильм 'Аватар'"):
            search_page = MainPage(driver).search("Аватар")
        with allure.step("Открыть страницу первого фильма"):
            film_page = search_page.open_first_film()
        with allure.step("Проверить, что название содержит 'Аватар'"):
            assert "Аватар" in film_page.get_title(), "Название фильма не соответствует"
        with allure.step("Проверить, что год отображается"):
            year = film_page.get_year()
            assert year != "", "Год не отображается"
            # Дополнительно проверяем, что год — это 4 цифры
            assert year.isdigit() and len(year) == 4, f"Год должен быть числом из 4 цифр, получено: {year}"

    @allure.story("Плеер")
    @allure.title("Запуск трейлера")
    @pytest.mark.ui
    def test_trailer_launch(self, driver):
        with allure.step("Найти фильм 'Аватар' и открыть его страницу"):
            film_page = MainPage(driver).search("Аватар").open_first_film()
        with allure.step("Нажать на кнопку 'Трейлер'"):
            film_page.open_trailer()
        with allure.step("Проверить, что плеер загрузился"):
            player = PlayerPage(driver)
            assert player.is_player_loaded(), "Плеер не загрузился"
