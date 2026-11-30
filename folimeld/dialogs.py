from html import escape
import logging
from .model import layout_with_cover

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QDialog, QDialogButtonBox,
                               QFormLayout, QHBoxLayout, QLabel, QLineEdit, QPlainTextEdit,
                               QPushButton, QSpinBox, QTabWidget, QVBoxLayout, QWidget,
                               QMessageBox)


class PropertiesDialog(QDialog):
    def __init__(self, model, tr, parent=None) -> None:
        super().__init__(parent)
        self.model, self.tr = model, tr
        self.setWindowTitle(tr("properties"))
        self.resize(500, 330)
        tabs = QTabWidget()
        summary = QWidget(); summary_form = QFormLayout(summary)
        metadata = model.doc.metadata
        filename = QLineEdit(model.path.name if model.path else "")
        filename.setReadOnly(True)
        self.title = QLineEdit(metadata.get("title", ""))
        self.author = QLineEdit(metadata.get("author", ""))
        self.subtitle = QLineEdit(metadata.get("subject", ""))
        self.keywords = QLineEdit(metadata.get("keywords", ""))
        for key, widget in (("filename", filename), ("title", self.title),
                            ("author", self.author), ("subtitle", self.subtitle),
                            ("keywords", self.keywords)):
            summary_form.addRow(tr(key), widget)
        details = QWidget(); details_form = QFormLayout(details)
        get_layout = getattr(model.doc, "get_pagelayout", None)
        if get_layout is None:
            get_layout = getattr(model.doc, "get_page_layout", None)
        page_layout = get_layout() if callable(get_layout) else getattr(model.doc, "pagelayout", "")
        version = metadata.get("format", "PDF 1.7").replace("PDF ", "")
        kind, catalog_version = model.doc.xref_get_key(model.doc.pdf_catalog(), "Version")
        if kind == "name":
            version = catalog_version.removeprefix("/")
        self.pdf_version = QComboBox()
        self.pdf_version.addItems(["1.0", "1.1", "1.2", "1.3", "1.4", "1.5", "1.6", "1.7", "2.0"])
        self.pdf_version.setCurrentText(version)
        self.page_layout = QComboBox()
        self.page_layout.addItems(["SinglePage", "OneColumn", "TwoColumnLeft",
                                   "TwoColumnRight", "TwoPageLeft", "TwoPageRight"])
        self.page_layout.setCurrentText(page_layout or "SinglePage")
        self.cover_page = QCheckBox(tr("yes"))
        self.cover_page.setChecked(page_layout in ("TwoColumnRight", "TwoPageRight"))
        self.scroll_direction = QComboBox()
        self.scroll_direction.addItem(tr("left_to_right"), False)
        self.scroll_direction.addItem(tr("right_to_left"), True)
        self.scroll_direction.setCurrentIndex(1 if self._is_right_to_left() else 0)
        self.page_display = QLabel()
        self.page_display.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        self.page_display.setTextFormat(Qt.TextFormat.RichText)
        self.page_display.setWordWrap(True)
        self.page_layout.currentTextChanged.connect(self._update_page_display)
        self.cover_page.toggled.connect(
            lambda _checked: self._update_page_display(self.page_layout.currentText())
        )
        self._update_page_display(self.page_layout.currentText())
        for key, widget in (("pdf_version", self.pdf_version),
                            ("page_layout", self.page_layout),
                            ("cover_page", self.cover_page),
                            ("scroll_direction", self.scroll_direction),
                            ("page_display", self.page_display)):
            details_form.addRow(tr(key), widget)
        page_display_label = details_form.labelForField(self.page_display)
        page_display_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        details_form.setAlignment(page_display_label, Qt.AlignmentFlag.AlignTop)
        tabs.addTab(summary, tr("summary")); tabs.addTab(details, tr("details"))
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(self.accept); buttons.rejected.connect(self.reject)
        layout_box = QVBoxLayout(self); layout_box.addWidget(tabs); layout_box.addWidget(buttons)

    def _update_page_display(self, page_layout: str) -> None:
        effective_layout = layout_with_cover(page_layout, self.cover_page.isChecked())
        cover_layout = effective_layout if effective_layout != page_layout else None
        descriptions = [self.tr("single_page_display" if page_layout in
                                ("SinglePage", "OneColumn") else "two_page_display")]
        if effective_layout in ("TwoColumnRight", "TwoPageRight"):
            descriptions.append(self.tr("show_cover_page"))
        if page_layout in ("OneColumn", "TwoColumnLeft", "TwoColumnRight"):
            descriptions.append(self.tr("scrolling_enabled"))
        descriptions = [escape(text) for text in descriptions]
        if cover_layout:
            notice = self.tr("change_page_layout", layout=cover_layout)
            descriptions.append(f"<b>{escape(notice)}</b>")
        self.page_display.setText("<br>".join(descriptions))

    def _is_right_to_left(self) -> bool:
        catalog = self.model.doc.pdf_catalog()
        return self.model.doc.xref_get_key(catalog, "ViewerPreferences/Direction")[1] == "/R2L"

    def accept(self) -> None:
        try:
            with self.model.transaction():
                self.model.set_metadata(self.title.text(), self.author.text(), self.subtitle.text(), self.keywords.text())
                self.model.set_details(
                    self.pdf_version.currentText(), self.page_layout.currentText(),
                    self.cover_page.isChecked(), bool(self.scroll_direction.currentData()),
                )
        except Exception as exc:
            logging.getLogger(__name__).exception('Cannot update PDF properties')
            QMessageBox.critical(self, self.tr("error"), str(exc))
            return
        super().accept()


class SplitPagesDialog(QDialog):
    """Dialog for choosing vertical (left/right) or horizontal (top/bottom) page split."""

    def __init__(self, tr, *, default_rtl: bool = False, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("split_pages"))
        self.resize(380, 180)
        form = QFormLayout()
        self.direction = QComboBox(self)
        self.direction.addItem(tr("split_vertical"), "vertical")
        self.direction.addItem(tr("split_horizontal"), "horizontal")
        form.addRow(tr("split_direction"), self.direction)
        self.rtl_order = QCheckBox(tr("split_rtl_order"), self)
        self.rtl_order.setChecked(default_rtl)
        form.addRow("", self.rtl_order)
        self.direction.currentIndexChanged.connect(
            lambda _i: self.rtl_order.setEnabled(self.direction.currentData() == "vertical")
        )
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(buttons)

    def selected_options(self) -> tuple[str, bool]:
        direction = str(self.direction.currentData() or "vertical")
        rtl = self.rtl_order.isChecked() and direction == "vertical"
        return direction, rtl


class TrimMarginsDialog(QDialog):
    """Dialog for uniform page margin trimming (0-40% clamped)."""

    def __init__(self, tr, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("trim_margins"))
        self.resize(360, 160)
        form = QFormLayout()
        self.percent = QSpinBox(self)
        self.percent.setRange(1, 40)
        self.percent.setValue(5)
        self.percent.setSuffix("%")
        form.addRow(tr("trim_percent_label"), self.percent)
        note = QLabel(tr("trim_margins_note"), self)
        note.setWordWrap(True)
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(note)
        layout.addWidget(buttons)

    def selected_percent(self) -> int:
        return int(self.percent.value())


class DiagnosticsDialog(QDialog):
    """View and optionally copy bounded local diagnostics logs (never auto-transmitted)."""

    def __init__(self, tr, log_text: str, log_path: str, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle(tr("diagnostics_title"))
        self.resize(720, 480)
        note = QLabel(tr("diagnostics_note"), self)
        note.setWordWrap(True)
        path_label = QLabel(log_path, self)
        path_label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.viewer = QPlainTextEdit(self)
        self.viewer.setReadOnly(True)
        self.viewer.setPlainText(log_text or tr("diagnostics_empty"))

        buttons = QHBoxLayout()
        self.copy_button = QPushButton(tr("diagnostics_copy"), self)
        self.copy_button.clicked.connect(self._copy_logs)
        self.close_button = QPushButton(tr("support_close"), self)
        self.close_button.clicked.connect(self.close)
        buttons.addWidget(self.copy_button)
        buttons.addStretch(1)
        buttons.addWidget(self.close_button)

        layout = QVBoxLayout(self)
        layout.addWidget(note)
        if log_path:
            layout.addWidget(path_label)
        layout.addWidget(self.viewer, 1)
        layout.addLayout(buttons)

    def _copy_logs(self) -> None:
        clipboard = QApplication.clipboard()
        if clipboard is not None:
            clipboard.setText(self.viewer.toPlainText())
