import sys
import logging
from pathlib import Path

from .source_profile import application_settings
from .distribution import sponsors_available

from PySide6.QtCore import QSize, QStandardPaths, QTimer, Qt
from PySide6.QtGui import QAction, QCloseEvent, QIcon, QKeySequence, QTransform
from PySide6.QtWidgets import (QApplication, QFileDialog, QMainWindow, QMessageBox,
                               QInputDialog, QLineEdit, QToolBar, QToolButton, QStyle,
                               QDialog, QLabel, QPushButton, QVBoxLayout)

from . import __version__
from .dialogs import DiagnosticsDialog, PropertiesDialog, SplitPagesDialog, TrimMarginsDialog
from .diagnostics import configure_logging, current_log_path, read_recent_logs
from .folder_dialog import select_image_folder
from .image_import import inventory
from .image_import_dialog import ImageImportDialog
from .help_dialog import HelpDialog
from .i18n import I18n, LANGUAGES, apply_layout_direction, install_qt_translator
from .language_dialog import LanguageDialog
from .model import PasswordRequiredError, PdfDocument
from .pdf_save import save_with_progress
from .preview_dialog import PreviewDialog
from .thumbnails import ThumbnailController
from .widgets import THUMBNAIL_SIZES, ThumbnailList
from .windows_integration import register_open_with, is_packaged
from .store_support import StoreSupport
from .store_update import StoreUpdateChecker, open_store_product_page, store_update_button_style
from .support_dialog import SponsorsDialog, SupportDialog, supporter_badge_style, supporter_icon
from .license_info import SOURCE_URL, license_documents


BUTTON_STYLES = {
    "icon_text": Qt.ToolButtonStyle.ToolButtonTextBesideIcon,
    "icon": Qt.ToolButtonStyle.ToolButtonIconOnly,
    "text": Qt.ToolButtonStyle.ToolButtonTextOnly,
}


class MainWindow(QMainWindow):
    def __init__(self, i18n: I18n | None = None) -> None:
        super().__init__()
        self.i18n = i18n or I18n()
        saved_style = application_settings().value("button_display", "text")
        self.button_display = saved_style if saved_style in BUTTON_STYLES else "text"
        self.model = PdfDocument()
        self._saving = False
        self.pages = ThumbnailList()
        self.thumbnails = ThumbnailController(
            self.pages, lambda: self.model.doc, lambda: self.thumbnail_size,
            lambda number: self.tr_("page", number=number), self.error,
        )
        try:
            size = int(application_settings().value("thumbnail_size", 288))
        except (TypeError, ValueError):
            size = 288
        self.thumbnail_size = size if size in THUMBNAIL_SIZES else 288
        self.pages.set_thumbnail_size(self.thumbnail_size)
        self.pages.page_moved.connect(self.reorder_page)
        self.pages.itemDoubleClicked.connect(lambda _item: self.preview_selected())
        self.setCentralWidget(self.pages)
        self.resize(1100, 760)
        self.support = StoreSupport(self) if is_packaged() else None
        self.store_update = StoreUpdateChecker(self) if is_packaged() else None
        self.support_dialog = None
        self.sponsors_dialog = None
        self.help_dialog = None
        self.sample_dialog = None
        self.empty_dialog = None
        self._empty_prompt_scheduled = False
        self._build_ui()
        if self.support:
            self.support.changed.connect(self._update_support)
            QTimer.singleShot(0, self.support.refresh)
        if self.store_update:
            self.store_update.changed.connect(self._update_store_update_ui)
            QTimer.singleShot(0, self.store_update.check)
        self.pages.itemSelectionChanged.connect(self.update_state)
        self.update_state()

    def tr_(self, key: str, **values: object) -> str:
        return self.i18n.tr(key, **values)

    def _action(self, key: str, slot, shortcut: str | None = None) -> QAction:
        action = QAction(self.tr_(key), self)
        action.triggered.connect(slot)
        if shortcut:
            action.setShortcut(shortcut)
        action.setObjectName(key)
        return action

    def _build_ui(self) -> None:
        self.setWindowTitle(self.tr_("app_name"))
        menu = self.menuBar(); menu.clear()
        file_menu = menu.addMenu(self.tr_("file"))
        edit_menu = menu.addMenu(self.tr_("edit"))
        settings_menu = menu.addMenu(self.tr_("settings"))
        help_menu = menu.addMenu(self.tr_("help"))
        self.open_action = self._action("open", self.open_pdf, "Ctrl+O")
        self.close_pdf_action = self._action("close_pdf", self.close_pdf, "Ctrl+W")
        self.save_action = self._action("save", self.save, "Ctrl+S")
        self.save_as_action = self._action("save_as", self.save_as, "Ctrl+Shift+S")
        self.export_selected_action = self._action("export_selected", self.export_selected, "Ctrl+Shift+E")
        self.undo_action = self._action("undo", self.undo)
        self.undo_action.setShortcuts(QKeySequence.StandardKey.Undo)
        self.redo_action = self._action("redo", self.redo)
        self.redo_action.setShortcuts(QKeySequence.StandardKey.Redo)
        edit_menu.addAction(self.undo_action)
        edit_menu.addAction(self.redo_action)
        edit_menu.addSeparator()
        self.preview_action = self._action("preview", self.preview_selected, "Space")
        self.insert_action = self._action("insert", self.insert_pdf, "Ctrl+I")
        self.insert_blank_action = self._action("insert_blank", self.insert_blank, "Ctrl+Shift+I")
        self.duplicate_action = self._action("duplicate", self.duplicate_selected, "Ctrl+D")
        self.split_action = self._action("split_pages", self.split_selected)
        self.trim_action = self._action("trim_margins", self.trim_selected)
        self.invert_selection_action = self._action("invert_selection", self.invert_selection, "Ctrl+Shift+A")
        self.delete_action = self._action("delete", self.delete_selected, "Delete")
        self.properties_action = self._action("properties", self.properties)
        self.properties_action.setIconText(self.tr_("properties_short"))
        self.right_binding_action = self._action(
            "right_binding", lambda: self.set_right_binding(False))
        self.right_binding_cover_action = self._action(
            "right_binding_cover", lambda: self.set_right_binding(True))
        self.set_password_action = self._action("set_password", self.set_password)
        self.remove_password_action = self._action("remove_password", self.remove_password)
        for action in (self.open_action, self.save_action, self.save_as_action, self.export_selected_action):
            file_menu.addAction(action)
        self.import_images_action = self._action("import_images", self.import_image_folder)
        file_menu.addAction(self.import_images_action)
        self.samples_action = self._action("samples", self.show_samples)
        file_menu.addAction(self.samples_action)
        file_menu.addAction(self.close_pdf_action)
        file_menu.addSeparator()
        file_menu.addAction(self.set_password_action)
        file_menu.addAction(self.remove_password_action)
        file_menu.addSeparator(); file_menu.addAction(self.properties_action)
        file_menu.addSeparator()
        self.exit_action = self._action("exit", self.close)
        self.exit_action.setShortcuts(QKeySequence.StandardKey.Quit)
        self.exit_action.setMenuRole(QAction.MenuRole.QuitRole)
        file_menu.addAction(self.exit_action)
        self.up_action = self._action("move_up", lambda: self.move(-1), "Alt+Up")
        self.down_action = self._action("move_down", lambda: self.move(1), "Alt+Down")
        self.left_action = self._action("rotate_left", lambda: self.rotate(-90), "Ctrl+Left")
        self.right_action = self._action("rotate_right", lambda: self.rotate(90), "Ctrl+Right")
        for action in (self.preview_action, self.insert_action, self.insert_blank_action,
                       self.duplicate_action, self.split_action, self.trim_action,
                       self.delete_action, self.invert_selection_action,
                       self.up_action, self.down_action,
                       self.left_action, self.right_action):
            edit_menu.addAction(action)
        self.language_action = self._action("language", self.select_language)
        settings_menu.addAction(self.language_action)
        settings_menu.addAction(self._action("image_size", self.change_image_size))
        settings_menu.addAction(self._action("button_display", self.change_button_display))
        self.help_action = self._action("help_usage", self.show_help, "F1")
        help_menu.addAction(self.help_action)
        self.diagnostics_action = self._action("diagnostics_title", self.show_diagnostics)
        help_menu.addAction(self.diagnostics_action)
        help_menu.addSeparator()
        help_menu.addAction(self._action("version_info", self.about))
        help_menu.addAction(self._action("licenses", self.show_licenses))
        if self.support:
            self.support_action = self._action("support_title", self.show_support)
            self.support_action.setIconVisibleInMenu(True)
            help_menu.addAction(self.support_action)
        if sponsors_available():
            self.sponsors_action = self._action("support_title", self.show_sponsors)
            help_menu.addAction(self.sponsors_action)
        toolbar = QToolBar(self.tr_("toolbar")); toolbar.setMovable(False)
        self.toolbar = toolbar
        toolbar.setToolButtonStyle(BUTTON_STYLES[self.button_display])
        icons = {
            "open": "SP_DialogOpenButton", "save": "SP_DialogSaveButton",
            "close_pdf": "SP_DialogCloseButton",
            "undo": "SP_ArrowBack", "redo": "SP_ArrowForward",
            "insert": "SP_FileDialogNewFolder", "insert_blank": "SP_FileIcon",
            "delete": "SP_TrashIcon", "move_up": "SP_ArrowUp",
            "move_down": "SP_ArrowDown", "rotate_left": "SP_BrowserReload",
            "rotate_right": "SP_BrowserReload", "properties": "SP_FileDialogDetailedView",
            "right_binding": "SP_ArrowLeft", "right_binding_cover": "SP_FileDialogContentsView",
        }
        for key, icon_name in icons.items():
            action = self.findChild(QAction, key)
            icon = self.style().standardIcon(getattr(QStyle.StandardPixmap, icon_name))
            if key == "rotate_left":
                icon = QIcon(icon.pixmap(32, 32).transformed(QTransform().scale(-1, 1)))
            action.setIcon(icon)
            action.setToolTip(action.text())
        self.addToolBar(toolbar)
        for action in (self.open_action, self.close_pdf_action, self.save_action, self.undo_action, self.redo_action, self.insert_action, self.insert_blank_action,
                       self.delete_action,
                       self.up_action,
                       self.down_action, self.left_action, self.right_action):
            toolbar.addAction(action)
        toolbar.addSeparator()
        for action in (self.properties_action, self.right_binding_action,
                       self.right_binding_cover_action):
            toolbar.addAction(action)
        self.statusBar().showMessage(self.tr_("ready"))
        self.supporter_badge: QToolButton | None = None
        if self.support:
            badge = QToolButton(self)
            badge.setObjectName("supporter_badge")
            badge.setAutoRaise(True)
            badge.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            badge.setIcon(supporter_icon())
            badge.setIconSize(QSize(18, 18))
            badge.setText(self.tr_("supporter_badge"))
            badge.setToolTip(self.tr_("support_thanks"))
            badge.setAccessibleName(self.tr_("supporter_badge"))
            badge.clicked.connect(self.show_support)
            badge.hide()
            self.statusBar().addPermanentWidget(badge)
            self.supporter_badge = badge
        self.store_update_button: QToolButton | None = None
        if self.store_update:
            update_btn = QToolButton(self)
            update_btn.setObjectName("store_update_button")
            update_btn.setAutoRaise(True)
            update_btn.setText(self.tr_("store_update_available"))
            update_btn.setToolTip(self.tr_("store_update_tooltip"))
            update_btn.setAccessibleName(self.tr_("store_update_available"))
            update_btn.setStyleSheet(store_update_button_style())
            update_btn.clicked.connect(self.open_store_update)
            update_btn.hide()
            self.statusBar().addPermanentWidget(update_btn)
            self.store_update_button = update_btn

    def _update_store_update_ui(self) -> None:
        if self.store_update_button is not None and self.store_update is not None:
            self.store_update_button.setVisible(self.store_update.update_available)

    def open_store_update(self) -> None:
        open_store_product_page()

    def show_sponsors(self):
        if self.sponsors_dialog is None:
            self.sponsors_dialog = SponsorsDialog(self.tr_, self)
        self.sponsors_dialog.show()
        self.sponsors_dialog.raise_()
        self.sponsors_dialog.activateWindow()

    def _update_support(self):
        if not self.support:
            return
        tier = self.support.highest_tier
        if tier:
            icon = supporter_icon(tier)
            self.support_action.setText(self.tr_(f"supporter_{tier}"))
            self.support_action.setIcon(icon)
        else:
            self.support_action.setText(self.tr_("support_title"))
            self.support_action.setIcon(QIcon())
        if self.supporter_badge is not None:
            if tier:
                badge_text = self.tr_(f"supporter_badge_{tier}")
                self.supporter_badge.setIcon(supporter_icon(tier))
                self.supporter_badge.setText(badge_text)
                self.supporter_badge.setAccessibleName(badge_text)
                self.supporter_badge.setStyleSheet(supporter_badge_style(tier))
                self.supporter_badge.setVisible(True)
            else:
                self.supporter_badge.setVisible(False)

    def show_support(self):
        if self.support_dialog is None:
            self.support_dialog = SupportDialog(self.support, self.tr_, self)
        self.support_dialog.show()
        self.support_dialog.raise_()
        self.support_dialog.activateWindow()
        self.support.refresh()

    def update_state(self) -> None:
        self.undo_action.setEnabled(self.model.can_undo)
        self.redo_action.setEnabled(self.model.can_redo)
        enabled = self.model.loaded
        for action in (self.close_pdf_action, self.save_action, self.save_as_action, self.insert_action,
                       self.properties_action, self.right_binding_action,
                       self.right_binding_cover_action, self.up_action, self.down_action,
                       self.left_action, self.right_action, self.set_password_action,
                       self.invert_selection_action):
            action.setEnabled(enabled)
        has_selection = enabled and bool(self.selected_rows())
        for action in (self.insert_blank_action, self.delete_action, self.duplicate_action,
                       self.split_action, self.trim_action, self.export_selected_action,
                       self.preview_action):
            action.setEnabled(has_selection)
        self.remove_password_action.setEnabled(enabled and self.model.password_protected)
        if enabled and self.empty_dialog is not None:
            self.empty_dialog.hide()
        name = self.model.path.name if self.model.path else self.tr_("untitled")
        dirty = " *" if self.model.dirty else ""
        self.setWindowTitle(f"{name}{dirty} — {self.tr_('app_name')}")

    def showEvent(self, event) -> None:
        super().showEvent(event)
        if not self._empty_prompt_scheduled:
            self._empty_prompt_scheduled = True
            QTimer.singleShot(0, self.show_empty_dialog)

    def show_empty_dialog(self) -> None:
        """Offer entry points without blocking any of the main window's menus."""
        if self.model.loaded or not self.isVisible():
            return
        if self.empty_dialog is None:
            dialog = QDialog(self)
            dialog.setWindowModality(Qt.WindowModality.NonModal)
            dialog.setWindowTitle(self.tr_("app_name"))
            layout = QVBoxLayout(dialog)
            layout.addWidget(QLabel(self.tr_("empty_document"), dialog))
            self.empty_open_button = QPushButton(self.tr_("open"), dialog)
            self.empty_import_button = QPushButton(self.tr_("import_images"), dialog)
            self.empty_samples_button = QPushButton(self.tr_("samples"), dialog)
            self.empty_samples_button.clicked.connect(self.show_samples)
            self.empty_close_button = QPushButton(self.tr_("close_pdf"), dialog)
            self.empty_open_button.clicked.connect(lambda: self.open_pdf())
            self.empty_import_button.clicked.connect(lambda: self.import_image_folder())
            self.empty_close_button.clicked.connect(dialog.reject)
            for button in (self.empty_open_button, self.empty_import_button,
                           self.empty_samples_button, self.empty_close_button):
                layout.addWidget(button)
            self.empty_dialog = dialog
        self.empty_dialog.show()

    def show_samples(self) -> None:
        from .sample_dialog import SampleDialog
        if self.sample_dialog is None:
            self.sample_dialog = SampleDialog(self.tr_, self, language=self.i18n.language)
            self.sample_dialog.selected.connect(self.open_path)
        self.sample_dialog.show()
        self.sample_dialog.raise_()
        self.sample_dialog.activateWindow()
        if not self.sample_dialog.loaded and self.sample_dialog.worker is None:
            self.sample_dialog.refresh_catalogue()

    def close_pdf(self) -> None:
        """Close the current PDF, leaving the application and its menus usable."""
        if not self.model.loaded or not self.confirm_discard():
            return
        self.thumbnails.clear()
        self.model.close()
        self.pages.clear()
        self.thumbnails.resume()
        self.update_state()
        self.statusBar().showMessage(self.tr_("ready"))
        self.show_empty_dialog()

    def confirm_discard(self) -> bool:
        if self._saving:
            return False
        if not self.model.dirty:
            return True
        dialog = QMessageBox(QMessageBox.Icon.Question, self.tr_("unsaved_title"),
                             self.tr_("unsaved_message"),
                             QMessageBox.StandardButton.Save | QMessageBox.StandardButton.Discard |
                             QMessageBox.StandardButton.Cancel, self)
        for button, key in (
            (QMessageBox.StandardButton.Save, "save"),
            (QMessageBox.StandardButton.Discard, "discard"),
            (QMessageBox.StandardButton.Cancel, "cancel"),
        ):
            dialog.button(button).setText(self.tr_(key))
        answer = QMessageBox.StandardButton(dialog.exec())
        if answer == QMessageBox.StandardButton.Save:
            return self.save()
        return answer == QMessageBox.StandardButton.Discard

    def open_pdf(self) -> None:
        if not self.confirm_discard(): return
        path = self.select_pdf(self.tr_("open"))
        if not path: return
        self._open_path(path)

    def import_image_folder(self) -> None:
        settings = application_settings()
        initial = str(settings.value("last_image_directory", "") or "")
        if not Path(initial).is_dir():
            initial = QStandardPaths.writableLocation(QStandardPaths.StandardLocation.PicturesLocation)
        folder = select_image_folder(self, self.tr_("import_images"), initial)
        if not folder:
            return
        settings.setValue("last_image_directory", folder)
        try:
            entries = inventory(folder)
            if not entries:
                QMessageBox.information(self, self.tr_("import_images"), self.tr_("image_empty"))
                return
            dialog = ImageImportDialog(entries, self.tr_, self)
            try:
                while dialog.exec():
                    if not self.confirm_discard():
                        return
                    if dialog.convert(self.model):
                        self.refresh()
                        return
            finally:
                dialog.deleteLater()
        except Exception as exc:
            self.error(exc)

    def select_pdf(self, title: str) -> str:
        """Select a PDF, starting in and remembering the last-used folder."""
        settings = application_settings()
        saved_directory = str(settings.value("last_open_directory", "") or "")
        pictures_directory = QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.PicturesLocation,
        )
        initial_directory = (
            saved_directory if Path(saved_directory).is_dir() else pictures_directory
        )
        path, _ = QFileDialog.getOpenFileName(
            self, title, initial_directory, "PDF (*.pdf)",
        )
        if path:
            settings.setValue("last_open_directory", str(Path(path).parent))
        return path

    def open_path(self, path: str) -> None:
        """Open a PDF path supplied by Explorer or another external caller."""
        if self.confirm_discard():
            self._open_path(path)

    def _open_path(self, path: str) -> None:
        password = None
        while True:
            try:
                self.model.open(path, password); self.refresh(); return
            except PasswordRequiredError:
                password, accepted = QInputDialog.getText(
                    self, self.tr_("password_required"), self.tr_("enter_password"),
                    QLineEdit.EchoMode.Password,
                )
                if not accepted:
                    return
            except Exception as exc:
                self.error(exc); return

    def insert_pdf(self) -> None:
        path = self.select_pdf(self.tr_("insert"))
        if not path: return
        try:
            rows = self.selected_rows()
            self.model.insert(path, max(rows) if rows else None)
            self.refresh(preserve_scroll=True)
        except Exception as exc:
            self.error(exc)

    def insert_blank(self) -> None:
        try:
            rows = self.selected_rows()
            if rows:
                self.refresh(self.model.insert_blank_after(rows), preserve_scroll=True)
        except Exception as exc:
            self.error(exc)

    def delete_selected(self) -> None:
        try:
            rows = self.selected_rows()
            if rows:
                self.refresh(self.model.delete_pages(rows), preserve_scroll=True)
        except ValueError:
            QMessageBox.warning(self, self.tr_("delete"), self.tr_("cannot_delete_all"))
        except Exception as exc:
            self.error(exc)

    def change_button_display(self) -> None:
        modes = list(BUTTON_STYLES)
        choices = [self.tr_("button_display_" + mode) for mode in modes]
        choice, accepted = QInputDialog.getItem(
            self, self.tr_("button_display"), self.tr_("button_display"), choices,
            modes.index(self.button_display), False,
        )
        if accepted:
            self.button_display = modes[choices.index(choice)]
            self.toolbar.setToolButtonStyle(BUTTON_STYLES[self.button_display])
            application_settings().setValue("button_display", self.button_display)

    def change_image_size(self) -> None:
        choices = [f"{size} px" for size in THUMBNAIL_SIZES]
        choice, accepted = QInputDialog.getItem(
            self, self.tr_("image_size"), self.tr_("image_size"), choices,
            THUMBNAIL_SIZES.index(self.thumbnail_size), False,
        )
        if not accepted:
            return
        size = THUMBNAIL_SIZES[choices.index(choice)]
        if size == self.thumbnail_size:
            return
        selection = self.selected_rows()
        self.thumbnail_size = size
        self.pages.set_thumbnail_size(size)
        application_settings().setValue("thumbnail_size", size)
        self.refresh(selection, preserve_scroll=True)

    def refresh(self, selection: list[int] | None = None,
                preserve_scroll: bool = False) -> None:
        self.thumbnails.refresh(selection, preserve_scroll)
        self.update_state()
        self.statusBar().showMessage(self.tr_("pages_count", count=self.pages.count()))

    def selected_rows(self) -> list[int]:
        return sorted(self.pages.row(item) for item in self.pages.selectedItems())

    def undo(self) -> None:
        try:
            if self.model.undo():
                self.refresh(self.selected_rows(), preserve_scroll=True)
        except Exception as exc:
            self.error(exc)

    def redo(self) -> None:
        try:
            if self.model.redo():
                self.refresh(self.selected_rows(), preserve_scroll=True)
        except Exception as exc:
            self.error(exc)

    def reorder_page(self, old: int, new: int) -> None:
        try:
            self.model.reorder(old, new)
            self.refresh([new])
        except Exception as exc:
            self.refresh()
            self.error(exc)

    def move(self, direction: int) -> None:
        rows = self.selected_rows()
        try:
            if rows:
                self.refresh(self.model.move_selected(rows, direction))
        except Exception as exc:
            self.error(exc)

    def rotate(self, degrees: int) -> None:
        rows = self.selected_rows()
        try:
            self.model.rotate(rows, degrees)
            self.refresh(rows)
        except Exception as exc:
            self.error(exc)

    @staticmethod
    def _normalize_pdf_path(path: str) -> str:
        """Ensure a single .pdf extension without duplicating .pdf.pdf."""
        cleaned = path.strip()
        while cleaned.lower().endswith(".pdf.pdf"):
            cleaned = cleaned[:-4]
        if cleaned and not cleaned.lower().endswith(".pdf"):
            cleaned += ".pdf"
        return cleaned

    def save(self) -> bool:
        if not self.model.path: return self.save_as()
        return self._save_to(str(self.model.path))

    def save_as(self) -> bool:
        path, _ = QFileDialog.getSaveFileName(
            self, self.tr_("save_as"), str(self.model.path or ""), "PDF (*.pdf)",
        )
        return self._save_to(self._normalize_pdf_path(path)) if path else False

    def export_selected(self) -> bool:
        rows = self.selected_rows()
        if not rows or self.model.doc is None:
            return False
        path, _ = QFileDialog.getSaveFileName(
            self, self.tr_("export_selected"), str(self.model.path or ""), "PDF (*.pdf)",
        )
        if not path:
            return False
        target = self._normalize_pdf_path(path)
        if self._saving:
            return False
        self._saving = True
        self.thumbnails.pause()
        try:
            self.model.export_selected(
                rows, target,
                writer=lambda document, destination, options:
                save_with_progress(document, destination, options, self, self.tr_("saving")),
            )
            self.statusBar().showMessage(self.tr_("exported_selected"), 4000)
            return True
        except Exception as exc:
            self.error(exc)
            return False
        finally:
            self._saving = False
            self.thumbnails.resume()

    def duplicate_selected(self) -> None:
        rows = self.selected_rows()
        if not rows:
            return
        try:
            created = self.model.duplicate_pages(rows)
            self.refresh(created, preserve_scroll=True)
        except Exception as exc:
            self.error(exc)

    def split_selected(self) -> None:
        rows = self.selected_rows()
        if not rows or self.model.doc is None:
            return
        catalog = self.model.doc.pdf_catalog()
        default_rtl = self.model.doc.xref_get_key(catalog, "ViewerPreferences/Direction")[1] == "/R2L"
        dialog = SplitPagesDialog(self.tr_, default_rtl=default_rtl, parent=self)
        if not dialog.exec():
            return
        direction, rtl = dialog.selected_options()
        try:
            created = self.model.split_pages(rows, direction=direction, rtl=rtl)
            self.refresh(created, preserve_scroll=True)
        except Exception as exc:
            self.error(exc)

    def trim_selected(self) -> None:
        rows = self.selected_rows()
        if not rows or self.model.doc is None:
            return
        dialog = TrimMarginsDialog(self.tr_, parent=self)
        if not dialog.exec():
            return
        try:
            updated = self.model.trim_margins(rows, dialog.selected_percent())
            self.refresh(updated, preserve_scroll=True)
        except Exception as exc:
            self.error(exc)

    def invert_selection(self) -> None:
        if not self.model.loaded:
            return
        selected = set(self.selected_rows())
        self.pages.blockSignals(True)
        try:
            for row in range(self.pages.count()):
                item = self.pages.item(row)
                if item is not None:
                    item.setSelected(row not in selected)
        finally:
            self.pages.blockSignals(False)
        self.update_state()

    def preview_selected(self) -> None:
        rows = self.selected_rows()
        if not rows or self.model.doc is None:
            return
        catalog = self.model.doc.pdf_catalog()
        rtl = self.model.doc.xref_get_key(catalog, "ViewerPreferences/Direction")[1] == "/R2L"
        dialog = PreviewDialog(self.model.doc, rows[0], self.tr_, rtl=rtl, parent=self)
        dialog.exec()

    def show_diagnostics(self) -> None:
        log_path = current_log_path()
        dialog = DiagnosticsDialog(
            self.tr_,
            read_recent_logs(),
            str(log_path) if log_path is not None else "",
            self,
        )
        dialog.exec()

    def _save_to(self, path: str) -> bool:
        if self._saving:
            return False
        self._saving = True
        self.thumbnails.pause()
        try:
            self.model.save(path, writer=lambda document, destination, options:
                            save_with_progress(document, destination, options, self, self.tr_("saving")))
            self.refresh(self.selected_rows(), preserve_scroll=True)
            self.statusBar().showMessage(self.tr_("saved"), 4000); return True
        except Exception as exc:
            self.error(exc); return False
        finally:
            self._saving = False
            self.thumbnails.resume()

    def properties(self) -> None:
        dialog = PropertiesDialog(self.model, self.tr_, self)
        accepted = dialog.exec()
        if self.thumbnails.document is not self.model.doc:
            self.refresh(self.selected_rows(), preserve_scroll=True)
        elif accepted:
            self.update_state()

    def set_right_binding(self, cover: bool) -> None:
        if not self.model.loaded:
            return
        try:
            version = self.model.doc.metadata.get("format", "PDF 1.7").replace("PDF ", "")
            kind, catalog_version = self.model.doc.xref_get_key(self.model.doc.pdf_catalog(), "Version")
            if kind == "name":
                version = catalog_version.removeprefix("/")
            self.model.set_details(
                version, "TwoPageRight" if cover else "TwoPageLeft", cover, True,
            )
            self.update_state()
        except Exception as exc:
            self.error(exc)

    def set_password(self) -> None:
        password, accepted = QInputDialog.getText(
            self, self.tr_("set_password"), self.tr_("new_password"),
            QLineEdit.EchoMode.Password,
        )
        if not accepted:
            return
        if not password:
            QMessageBox.warning(self, self.tr_("set_password"), self.tr_("password_empty"))
            return
        confirmation, accepted = QInputDialog.getText(
            self, self.tr_("set_password"), self.tr_("confirm_password"),
            QLineEdit.EchoMode.Password,
        )
        if not accepted:
            return
        if password != confirmation:
            QMessageBox.warning(self, self.tr_("set_password"), self.tr_("password_mismatch"))
            return
        try:
            self.model.set_view_password(password)
            self.update_state()
            self.statusBar().showMessage(self.tr_("password_set"), 4000)
        except Exception as exc:
            self.error(exc)

    def remove_password(self) -> None:
        answer = QMessageBox.question(
            self, self.tr_("remove_password"), self.tr_("remove_password_confirm"),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if answer == QMessageBox.StandardButton.Yes:
            try:
                self.model.set_view_password(None)
                self.update_state()
                self.statusBar().showMessage(self.tr_("password_removed"), 4000)
            except Exception as exc:
                self.error(exc)

    def select_language(self) -> None:
        dialog = LanguageDialog(self.tr_, self.i18n.language, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            selected = dialog.selected_language
            if selected and selected != self.i18n.language:
                self.change_language(selected)

    def change_language(self, language: str) -> None:
        application_settings().setValue("language", language)
        QMessageBox.information(self, self.tr_("language"), self.tr_("restart_required"))

    def show_help(self) -> None:
        if self.help_dialog is None:
            self.help_dialog = HelpDialog(self.tr_, (
                self.open_action, self.save_action, self.save_as_action,
                self.export_selected_action, self.undo_action, self.redo_action,
                self.preview_action, self.insert_action, self.insert_blank_action,
                self.duplicate_action, self.delete_action, self.invert_selection_action,
                self.up_action, self.down_action, self.left_action,
                self.right_action, self.help_action,
            ), self)
        self.help_dialog.show()
        self.help_dialog.raise_()
        self.help_dialog.activateWindow()

    def about(self) -> None:
        text = self.tr_("version_text", version=__version__)
        text += "\n\nCopyright (C) 2026 Takuma Yamada"
        tier = self.support.highest_tier if self.support else None
        if tier:
            box = QMessageBox(self)
            box.setWindowTitle(self.tr_("version_info"))
            box.setIconPixmap(supporter_icon(tier).pixmap(64, 64))
            badge_text = self.tr_(f"supporter_badge_{tier}")
            box.setText(f"{text}\n\n{badge_text} — {self.tr_('support_thanks')}")
            box.setStandardButtons(QMessageBox.StandardButton.Ok)
            box.exec()
            return
        QMessageBox.about(self, self.tr_("version_info"), text)

    def show_licenses(self) -> None:
        from PySide6.QtWidgets import (QDialog, QDialogButtonBox, QLabel,
                                       QTabWidget, QTextBrowser, QVBoxLayout)

        dialog = QDialog(self)
        dialog.setWindowTitle(self.tr_("licenses"))
        dialog.resize(680, 520)
        layout = QVBoxLayout(dialog)
        layout.addWidget(QLabel("Folimeld\nCopyright (C) 2026 Takuma Yamada"))
        notice = QLabel(self.tr_("license_summary"))
        notice.setWordWrap(True)
        layout.addWidget(notice)
        source = QLabel(f'<a href="{SOURCE_URL}">{self.tr_("source_code")}</a>')
        source.setOpenExternalLinks(True)
        layout.addWidget(source)
        tabs = QTabWidget()
        for title, document in license_documents():
            browser = QTextBrowser()
            browser.setPlainText(document)
            tabs.addTab(browser, title)
        layout.addWidget(tabs)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Close)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        dialog.exec()

    def error(self, error: Exception) -> None:
        logging.getLogger(__name__).error('PDF operation failed',
                                         exc_info=(type(error), error, error.__traceback__))
        # Rollback replaces the PDF object; rebuild pending previews as well.
        if self.thumbnails.document is not self.model.doc:
            self.refresh(self.selected_rows(), preserve_scroll=True)
        QMessageBox.critical(self, self.tr_("error"), str(error))

    def closeEvent(self, event: QCloseEvent) -> None:
        if self.sample_dialog is not None and self.sample_dialog.worker is not None:
            self.sample_dialog.cancel_work()
            self.sample_dialog.worker.finished.connect(
                self.close, Qt.ConnectionType.SingleShotConnection)
            event.ignore()
            return
        if self.confirm_discard():
            if self.sample_dialog is not None:
                self.sample_dialog.close()
            if self.empty_dialog is not None:
                self.empty_dialog.hide()
            self.thumbnails.clear()
            self.model.close(); event.accept()
        else: event.ignore()


def run(*, source_uv: bool = False, distribution: str | None = None) -> int:
    if distribution == "desktop":
        from .desktop_profile import validate_desktop_environment
        validate_desktop_environment()
        if source_uv:
            raise RuntimeError("Desktop and uv profiles cannot be combined.")
    elif distribution == "uv-tool":
        from .uv_tool_profile import validate_uv_tool_runtime_context
        validate_uv_tool_runtime_context()
        if source_uv:
            raise RuntimeError("uv-tool and source uv profiles cannot be combined.")
    elif distribution is not None:
        if (distribution != "homebrew" or sys.platform != "darwin"
                or getattr(sys, "frozen", False) or source_uv):
            raise RuntimeError("The Homebrew entry point requires an unfrozen macOS process.")
    app = QApplication(sys.argv)
    app.setProperty("folimeld_distribution", distribution)
    app.setOrganizationName("Folimeld")
    app.setApplicationName("Folimeld-Desktop" if distribution == "desktop"
                           else "Folimeld-UV-Tool" if distribution == "uv-tool"
                           else "Folimeld-UV" if source_uv else "Folimeld")
    if distribution == "desktop":
        from .desktop_profile import activate_desktop_profile
        configure_logging(activate_desktop_profile(__version__), strict=True)
    elif distribution == "uv-tool":
        from .uv_tool_profile import activate_uv_tool_profile
        configure_logging(activate_uv_tool_profile(__version__), strict=True)
    elif source_uv:
        from .source_profile import activate_source_profile
        configure_logging(activate_source_profile(__version__), strict=True)
    else:
        configure_logging(Path(QStandardPaths.writableLocation(
            QStandardPaths.StandardLocation.AppLocalDataLocation)) / 'logs')
    app.setDesktopFileName("folimeld")
    i18n = I18n()
    _qt_translator = install_qt_translator(app, i18n.language)
    apply_layout_direction(app, i18n.language)
    from .resources import resource_root as get_resource_root
    resource_root = get_resource_root()
    icon_path = resource_root / "assets" / "icon_256x256.png"
    if not icon_path.exists():
        icon_path = resource_root / "assets" / "Folimeld.iconset" / "icon_256x256.png"
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))
    try:
        if distribution not in {"desktop", "uv-tool"}:
            register_open_with()
    except OSError:
        # Registry integration must never prevent the editor from starting.
        pass
    window = MainWindow(i18n); window.show()
    if len(sys.argv) > 1:
        path = sys.argv[1]
        QTimer.singleShot(0, lambda: window.open_path(path))
    return app.exec()

