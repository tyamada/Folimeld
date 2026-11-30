"""Zoomable page preview dialog with drag panning and RTL navigation."""
from __future__ import annotations

from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QImage, QKeyEvent, QMouseEvent, QPixmap, QWheelEvent
from PySide6.QtWidgets import (
    QCheckBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
)
import pymupdf as fitz


class _PanScrollArea(QScrollArea):
    """Scroll area supporting left-button drag panning and Ctrl+Wheel zoom."""

    def __init__(self, on_zoom, parent=None) -> None:
        super().__init__(parent)
        self._on_zoom = on_zoom
        self._dragging = False
        self._drag_origin = QPoint()
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setWidgetResizable(False)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._dragging = True
            self._drag_origin = event.position().toPoint()
            self.setCursor(Qt.CursorShape.ClosedHandCursor)
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if self._dragging:
            current = event.position().toPoint()
            delta = current - self._drag_origin
            self._drag_origin = current
            self.horizontalScrollBar().setValue(self.horizontalScrollBar().value() - delta.x())
            self.verticalScrollBar().setValue(self.verticalScrollBar().value() - delta.y())
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton and self._dragging:
            self._dragging = False
            self.unsetCursor()
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def wheelEvent(self, event: QWheelEvent) -> None:
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            delta = event.angleDelta().y()
            if delta:
                self._on_zoom(0.25 if delta > 0 else -0.25)
                event.accept()
                return
        super().wheelEvent(event)


class PreviewDialog(QDialog):
    """High-resolution page preview with 1x-5x zoom, drag pan, and RTL reading order."""

    MIN_ZOOM = 1.0
    MAX_ZOOM = 5.0

    def __init__(self, doc: fitz.Document, row: int, tr, *, rtl: bool = False, parent=None) -> None:
        super().__init__(parent)
        self._doc = doc
        self._tr = tr
        self._row = max(0, min(row, max(0, doc.page_count - 1)))
        self._zoom = 1.0
        self.setWindowTitle(tr("preview"))
        self.resize(960, 760)

        controls = QHBoxLayout()
        self.prev_button = QPushButton(tr("preview_prev"))
        self.next_button = QPushButton(tr("preview_next"))
        self.page_label = QLabel()
        self.zoom_out_button = QPushButton("-")
        self.zoom_out_button.setToolTip(tr("preview_zoom_out"))
        self.zoom_reset_button = QPushButton("100%")
        self.zoom_reset_button.setToolTip(tr("preview_zoom_reset"))
        self.zoom_in_button = QPushButton("+")
        self.zoom_in_button.setToolTip(tr("preview_zoom_in"))
        self.rtl_checkbox = QCheckBox(tr("right_to_left"))
        self.rtl_checkbox.setChecked(rtl)
        self.close_button = QPushButton(tr("support_close"))

        self.prev_button.clicked.connect(lambda: self.step(-1))
        self.next_button.clicked.connect(lambda: self.step(1))
        self.zoom_out_button.clicked.connect(lambda: self.adjust_zoom(-0.25))
        self.zoom_reset_button.clicked.connect(lambda: self.set_zoom(1.0))
        self.zoom_in_button.clicked.connect(lambda: self.adjust_zoom(0.25))
        self.close_button.clicked.connect(self.close)

        for widget in (
            self.prev_button,
            self.next_button,
            self.page_label,
            self.zoom_out_button,
            self.zoom_reset_button,
            self.zoom_in_button,
            self.rtl_checkbox,
        ):
            controls.addWidget(widget)
        controls.addStretch(1)
        controls.addWidget(self.close_button)

        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.scroll = _PanScrollArea(self.adjust_zoom, self)
        self.scroll.setWidget(self.image_label)

        layout = QVBoxLayout(self)
        layout.addLayout(controls)
        layout.addWidget(self.scroll, 1)
        self._render()

    @property
    def current_row(self) -> int:
        return self._row

    @property
    def zoom_level(self) -> float:
        return self._zoom

    def set_zoom(self, zoom: float) -> None:
        clamped = round(max(self.MIN_ZOOM, min(self.MAX_ZOOM, zoom)), 2)
        if clamped != self._zoom:
            self._zoom = clamped
            self._render()

    def adjust_zoom(self, delta: float) -> None:
        self.set_zoom(self._zoom + delta)

    def step(self, delta: int) -> None:
        target = max(0, min(self._doc.page_count - 1, self._row + delta))
        if target != self._row:
            self._row = target
            self._render()

    def keyPressEvent(self, event: QKeyEvent) -> None:
        key = event.key()
        if key == Qt.Key.Key_Left:
            self.step(1 if self.rtl_checkbox.isChecked() else -1)
            event.accept()
            return
        if key == Qt.Key.Key_Right:
            self.step(-1 if self.rtl_checkbox.isChecked() else 1)
            event.accept()
            return
        if key == Qt.Key.Key_Home:
            self._row = 0
            self._render()
            event.accept()
            return
        if key == Qt.Key.Key_End and self._doc.page_count > 0:
            self._row = self._doc.page_count - 1
            self._render()
            event.accept()
            return
        if key in (Qt.Key.Key_Plus, Qt.Key.Key_Equal):
            self.adjust_zoom(0.25)
            event.accept()
            return
        if key == Qt.Key.Key_Minus:
            self.adjust_zoom(-0.25)
            event.accept()
            return
        if key == Qt.Key.Key_0:
            self.set_zoom(1.0)
            event.accept()
            return
        super().keyPressEvent(event)

    def _render(self) -> None:
        count = self._doc.page_count
        if count == 0:
            self.image_label.clear()
            self.page_label.setText("0 / 0")
            return
        page = self._doc[self._row]
        base_scale = 1.5
        pix = page.get_pixmap(matrix=fitz.Matrix(base_scale * self._zoom, base_scale * self._zoom), alpha=False)
        image = QImage(pix.samples, pix.width, pix.height, pix.stride, QImage.Format.Format_RGB888).copy()
        self.image_label.setPixmap(QPixmap.fromImage(image))
        self.image_label.adjustSize()
        self.page_label.setText(self._tr("preview_page_status", current=self._row + 1, total=count))
        self.zoom_reset_button.setText(f"{int(round(self._zoom * 100))}%")
        self.prev_button.setEnabled(self._row > 0)
        self.next_button.setEnabled(self._row < count - 1)
        self.zoom_out_button.setEnabled(self._zoom > self.MIN_ZOOM)
        self.zoom_in_button.setEnabled(self._zoom < self.MAX_ZOOM)
