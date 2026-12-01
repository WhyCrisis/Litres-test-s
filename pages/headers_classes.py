from playwright.sync_api import Page
import re

class HeaderPage:
    def __init__(self, page:Page):
        self.page = page

        #Логотип
        self.logo = page.get_by_test_id("header--logo")

        #Кнопка каталога
        self.catalog_genres = page.get_by_test_id("header-catalog-button")
        self.catalog_close_button = page.get_by_test_id("icon_close")
        self.catalog_genres_all = page.get_by_role("link", name=re.compile(r"Все .* жанра"))

        #Поисковик
        self.top_search_trigger = page.get_by_test_id("search__input")
        self.top_search_find_button = page.get_by_test_id("search__button")
        self.find_page = page.get_by_test_id("search-title__wrapper")

        #Пользовательские разделы
        self.bonus_button = page.get_by_role("link", name = "Бонусы")
        self.cart_button = page.get_by_role("link", name = "Корзина")
        self.mybooks_button = page.get_by_role("link", name = "Мои книги")
        self.login_button = page.get_by_role("link", name = "Войти")

    def open(self, path: str = "/"):
        self.page.goto(path)

    def top_search_input(self, book_name: str):
        self.top_search_trigger.click()
        self.top_search_trigger.fill(book_name)
        self.top_search_find_button.click()

    def use(self, component_class):
        return component_class(self.page)

class HeaderCatalogPage:
    def __init__(self, page:Page):
        self.scope = page.get_by_test_id ("popup__genreContainer--wrapper")
        self.columns = self.scope.locator(".yCj_CG_column")

    def wait_catalog_menu_opened(self, timeout: int = 7000):
        self.scope.wait_for(state= "visible", timeout=timeout)
        return self

    def get_column_title(self, column):
        return column.get_by_test_id("popup__genreTitle")