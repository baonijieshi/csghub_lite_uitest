"""Image Generation page tests."""

import pytest
from pages.image_gen_page import ImageGenPage


@pytest.mark.smoke
class TestImageGenPageLoad:
    """Page load and basic structure."""

    def test_page_loads(self, image_gen_page: ImageGenPage):
        assert image_gen_page.is_page_loaded()

    def test_prompt_input_visible(self, image_gen_page: ImageGenPage):
        assert image_gen_page.prompt_input.is_visible()


class TestImageGenModelSelector:
    """Model selector."""

    def test_model_selector_visible(self, image_gen_page: ImageGenPage):
        assert image_gen_page.model_selector.is_visible()


class TestImageGenParams:
    """Generation parameters section."""

    def test_params_section_visible(self, image_gen_page: ImageGenPage):
        assert image_gen_page.params_section.is_visible()

    def test_generate_button_visible(self, image_gen_page: ImageGenPage):
        assert image_gen_page.generate_button.is_visible()

    def test_can_enter_prompt(self, image_gen_page: ImageGenPage):
        image_gen_page.enter_prompt("A cat sitting on a sofa")
        assert image_gen_page.get_prompt_text() == "A cat sitting on a sofa"
