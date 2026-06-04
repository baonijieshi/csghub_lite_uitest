"""Dashboard page tests."""

import pytest
from pages.dashboard_page import DashboardPage


@pytest.mark.smoke
class TestDashboardResources:
    """Resource utilisation section (CPU / RAM / GPU cards)."""

    def test_resource_cards_visible(self, dashboard_page: DashboardPage):
        """Dashboard shows CPU, RAM, and GPU resource cards."""
        assert dashboard_page.get_resource_card_count() == 3

    def test_cpu_card_visible(self, dashboard_page: DashboardPage):
        assert dashboard_page.cpu_card.is_visible()

    def test_ram_card_visible(self, dashboard_page: DashboardPage):
        assert dashboard_page.ram_card.is_visible()

    def test_gpu_card_visible(self, dashboard_page: DashboardPage):
        assert dashboard_page.gpu_card.is_visible()


class TestDashboardActiveModels:
    """Active (running) models section."""

    def test_no_models_shows_empty_state(self, dashboard_page: DashboardPage):
        """When no models are running, an empty-state message is shown."""
        if not dashboard_page.has_running_models():
            assert dashboard_page.no_models_message.is_visible()

    def test_running_models_table_visible_when_models_exist(self, dashboard_page: DashboardPage):
        """If models are running, the table is present."""
        if dashboard_page.has_running_models():
            assert dashboard_page.running_models_table.is_visible()
            assert len(dashboard_page.get_running_model_names()) > 0


class TestDashboardLogs:
    """Live logs panel."""

    def test_logs_section_visible(self, dashboard_page: DashboardPage):
        assert dashboard_page.logs_section.is_visible()

    def test_log_container_visible(self, dashboard_page: DashboardPage):
        assert dashboard_page.log_container.is_visible()

    def test_streaming_indicator_visible(self, dashboard_page: DashboardPage):
        assert dashboard_page.streaming_indicator.is_visible()

    def test_clear_logs_button_clickable(self, dashboard_page: DashboardPage):
        """The clear-logs button is present and clickable."""
        assert dashboard_page.clear_logs_button.is_visible()
        dashboard_page.clear_logs()
