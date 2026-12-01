from playwright.sync_api import expect
from pages.headers_classes import HeaderPage, HeaderCatalogPage
import pytest
from data.datamainstream import genres_to_be
import re

def verify_columns_structure(self):
        all_columns = self.columns.all()
        assert len(all_columns) > 0, "Columns not found!"

        for column in all_columns:
            expect(column).to_be_visible()
            title = (column).get_by_test_id("popup__genreTitle")
            expect(title).to_be_visible()
            expect(title).not_to_be_empty()
            expect(title).to_have_attribute("href", re.compile(r"^/.+/$"))
        return self

def expected_genres_count(self, expected_count: int):
    expect(self.columns).to_have_count(expected_count)
    return self




class TestGenresContainer:
    @pytest.mark.parametrize("expected_count", [genres_to_be])
    def test_check_title_box(self, header: HeaderPage, expected_count: int):
        header.open()
        header.catalog_genres.click()

        catalog = header.use(HeaderCatalogPage).wait_catalog_menu_opened()

        expect(catalog.columns).to_have_count(expected_count)
        all_columns = catalog.columns.all()
        assert len(all_columns) > 0

        for column in all_columns:
            expect(column).to_be_visible()
            title = catalog.get_column_title(column)
            expect(title).to_be_visible()
            expect(title).not_to_be_empty()
            expect(title).to_have_attribute("href", re.compile(r"^/.+$"))
