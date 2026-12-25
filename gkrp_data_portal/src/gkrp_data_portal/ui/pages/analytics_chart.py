"""NiceGUI page: Analytics (CHART — legacy, redirects to split pages).

This page is deprecated in favour of the split chart pages:
- /analytics/chart_fragments  (fragments + ornaments)
- /analytics/chart_finds      (finds)

Kept for backwards-compatibility; redirects to chart_fragments.
"""

from __future__ import annotations

from nicegui import ui

from .analytics_common import (
    CHART_FINDS_ROUTE,
    CHART_FRAGMENTS_ROUTE,
)
from gkrp_data_portal.ui.lang import t


@ui.page("/analytics")
def page_analytics_index() -> None:
    ui.label(t("title_analytics")).classes("text-h5 text-blue-600")
    with ui.row().classes("gap-2"):
        ui.button(
            t("btn_chart_fragments"),
            on_click=lambda: ui.navigate.to(CHART_FRAGMENTS_ROUTE),
            icon="bar_chart",
        )
        ui.button(
            t("btn_chart_finds"),
            on_click=lambda: ui.navigate.to(CHART_FINDS_ROUTE),
            icon="show_chart",
        )
        ui.button(
            t("btn_table_view"),
            on_click=lambda: ui.navigate.to("/analytics/table"),
            icon="table_chart",
        )


@ui.page("/analytics/chart")
def page_analytics_chart() -> None:
    """Legacy chart page — redirects to the split fragments chart page."""
    ui.navigate.to(CHART_FRAGMENTS_ROUTE)
