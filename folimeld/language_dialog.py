from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QVBoxLayout,
    QWidget,
)

from .i18n import LANGUAGES, LANGUAGE_ENGLISH_NAMES


class LanguageDialog(QDialog):
    """Searchable language selector dialog suitable for 60+ UI languages."""

    def __init__(
        self,
        tr: Callable[[str], str],
        current_language: str,
        parent: QWidget | None = None,
    ) -> None:
        super().__init__(parent)
        self._selected_language = current_language
        self.setWindowTitle(tr("language"))
        self.resize(420, 500)

        layout = QVBoxLayout(self)

        self.search_edit = QLineEdit(self)
        self.search_edit.setClearButtonEnabled(True)
        self.search_edit.setPlaceholderText(tr("language_search_placeholder"))
        self.search_edit.textChanged.connect(self._apply_filter)
        layout.addWidget(self.search_edit)

        self.list_widget = QListWidget(self)
        self.list_widget.itemDoubleClicked.connect(self._accept_item)
        self.list_widget.currentItemChanged.connect(self._sync_ok_button)
        layout.addWidget(self.list_widget)

        self.buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel,
            self,
        )
        cancel_btn = self.buttons.button(QDialogButtonBox.StandardButton.Cancel)
        if cancel_btn is not None:
            cancel_btn.setText(tr("cancel"))
        self.buttons.accepted.connect(self._accept_current)
        self.buttons.rejected.connect(self.reject)
        layout.addWidget(self.buttons)

        self._populate(current_language)

    def _populate(self, current_language: str) -> None:
        self.list_widget.clear()
        current_item: QListWidgetItem | None = None
        for code, native_name in LANGUAGES.items():
            display_code = code.replace("_", "-")
            item = QListWidgetItem(f"{native_name} ({display_code})")
            item.setData(Qt.ItemDataRole.UserRole, code)
            english_name = LANGUAGE_ENGLISH_NAMES.get(code, "")
            search_blob = f"{native_name} {english_name} {code} {display_code}".lower()
            item.setData(Qt.ItemDataRole.UserRole + 1, search_blob)
            self.list_widget.addItem(item)
            if code == current_language:
                current_item = item
        if current_item is not None:
            self.list_widget.setCurrentItem(current_item)
            self.list_widget.scrollToItem(current_item)
        self._sync_ok_button()

    def _apply_filter(self, raw_query: str) -> None:
        query = raw_query.strip().lower().replace("_", "-")
        alt_query = raw_query.strip().lower().replace("-", "_")
        first_visible: QListWidgetItem | None = None
        current_visible = False
        current = self.list_widget.currentItem()
        for row in range(self.list_widget.count()):
            item = self.list_widget.item(row)
            if item is None:
                continue
            blob = str(item.data(Qt.ItemDataRole.UserRole + 1) or "")
            matches = not query or query in blob or alt_query in blob
            item.setHidden(not matches)
            if matches:
                if first_visible is None:
                    first_visible = item
                if item is current:
                    current_visible = True
        if not current_visible:
            self.list_widget.setCurrentItem(first_visible)
        self._sync_ok_button()

    def _sync_ok_button(self, *_args: object) -> None:
        ok_btn = self.buttons.button(QDialogButtonBox.StandardButton.Ok)
        if ok_btn is not None:
            item = self.list_widget.currentItem()
            ok_btn.setEnabled(item is not None and not item.isHidden())

    def _accept_item(self, item: QListWidgetItem | None) -> None:
        if item is not None and not item.isHidden():
            self._selected_language = str(item.data(Qt.ItemDataRole.UserRole) or "")
            self.accept()

    def _accept_current(self) -> None:
        item = self.list_widget.currentItem()
        if item is not None and not item.isHidden():
            self._selected_language = str(item.data(Qt.ItemDataRole.UserRole) or "")
            self.accept()

    @property
    def selected_language(self) -> str:
        return self._selected_language
