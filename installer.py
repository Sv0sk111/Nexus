"""The setup wizard: Welcome → License → Location → Installing → Finish."""
from __future__ import annotations

import os
import shutil
from pathlib import Path

from PySide6.QtCore import QSize, Qt, QTimer, Signal
from PySide6.QtWidgets import (QFileDialog, QFrame, QHBoxLayout, QLineEdit, QMessageBox,
                               QTextEdit, QVBoxLayout, QWidget)

import config

from main import (CheckBox, DANGER, FadeStack, FramelessWindow, GradientProgress, IconTile,
                  InstallWorker, LogoMark, STAGES, SidePanel, StepIndicator, SuccessMark,
                  TitleBar, button, card, label)

P_WELCOME, P_LICENSE, P_LOCATION, P_INSTALL, P_FINISH = range(5)
STEPS = ["Welcome", "License", "Location", "Installing", "Finish"]
TIPS = [
    "Tip: you can change memory allocation any time in the launcher's Settings.",
    "Tip: mods can be switched on and off individually from the Mods tab.",
]


def _page(margins=(40, 6, 40, 14)) -> tuple[QWidget, QVBoxLayout]:
    w = QWidget()
    lay = QVBoxLayout(w)
    lay.setContentsMargins(*margins)
    lay.setSpacing(0)
    return w, lay


def _info_tile(title: str) -> tuple[QFrame, object]:
    f = card()
    lay = QVBoxLayout(f)
    lay.setContentsMargins(16, 12, 16, 12)
    lay.setSpacing(2)
    lay.addWidget(label(title, "dim"))
    value = label("", "h3")
    lay.addWidget(value)
    return f, value


def _fmt_size(n: float) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{n:.0f} {unit}" if unit in ("B", "KB") else f"{n:.1f} {unit}"
        n /= 1024
    return ""


class InstallerWindow(FramelessWindow):
    install_finished = Signal(bool)          

    def __init__(self) -> None:
        super().__init__(f"{config.APP_FULL_NAME} Setup", QSize(820, 540))
        self._worker: InstallWorker | None = None
        self._target = self._shown = 0.0
        self._worker_done = False
        self._running = False
        self._allow_close = False

        self._timer = QTimer(self)
        self._timer.setInterval(16)
        self._timer.timeout.connect(self._tick)

        root = QHBoxLayout(self.card)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)
        root.addWidget(self._build_side())

        right = QVBoxLayout()
        right.setContentsMargins(0, 0, 0, 0)
        right.setSpacing(0)
        right.addWidget(TitleBar(self, ""))
        self.stack = FadeStack()
        for build in (self._page_welcome, self._page_license, self._page_location,
                      self._page_install, self._page_finish):
            self.stack.addWidget(build())
        right.addWidget(self.stack, 1)
        right.addWidget(self._build_footer())
        root.addLayout(right, 1)

        self._validate_path()
        self._sync_nav()

    
    def _build_side(self) -> QWidget:
        side = SidePanel()
        side.setFixedWidth(250)
        lay = QVBoxLayout(side)
        lay.setContentsMargins(30, 34, 22, 26)
        lay.setSpacing(0)

        head = QHBoxLayout()
        head.setSpacing(12)
        head.addWidget(LogoMark(44))
        text = QVBoxLayout()
        text.setSpacing(0)
        name = label(config.APP_NAME, "h3")
        name.setStyleSheet("font-size:18px; font-weight:700;")
        text.addWidget(name)
        text.addWidget(label(config.TAGLINE, "dim"))
        head.addLayout(text)
        head.addStretch(1)
        lay.addLayout(head)
        lay.addSpacing(44)

        self.steps = StepIndicator(STEPS)
        lay.addWidget(self.steps)
        lay.addStretch(1)
        lay.addWidget(label(f"Version {config.APP_VERSION}", "dim"))
        lay.addWidget(label(f"© {config.PUBLISHER}", "dim"))
        return side

    def _build_footer(self) -> QWidget:
        foot = QFrame()
        foot.setObjectName("footer")
        foot.setFixedHeight(74)
        lay = QHBoxLayout(foot)
        lay.setContentsMargins(30, 0, 30, 4)
        lay.setSpacing(10)
        self.btn_cancel = button("Cancel", "ghost")
        self.btn_back = button("Back", "secondary")
        self.btn_next = button("Next", "primary")
        self.btn_next.setMinimumWidth(124)
        self.btn_cancel.clicked.connect(self.close)
        self.btn_back.clicked.connect(self._back)
        self.btn_next.clicked.connect(self._next)
        lay.addWidget(self.btn_cancel)
        lay.addStretch(1)
        lay.addWidget(self.btn_back)
        lay.addWidget(self.btn_next)
        return foot

    
    def _page_welcome(self) -> QWidget:
        w, lay = _page()
        lay.addSpacing(10)
        lay.addWidget(label("SETUP WIZARD", "eyebrow"))
        lay.addSpacing(8)
        lay.addWidget(label(f"Welcome to {config.APP_FULL_NAME}", "h1", wrap=True))
        lay.addSpacing(12)
        lay.addWidget(label("This wizard installs the launcher and downloads the latest mod files "
                            "to your computer. It only takes a minute.", "muted", wrap=True))
        lay.addSpacing(28)
        for icon, title, desc in (
            ("download", "Latest mods, delivered", "Setup fetches the newest mod files for you."),
            ("shield", "Verified installation", "Files are checked before the launcher opens."),
            ("bolt", "Ready in a minute", "One click to install, one click to play."),
        ):
            row = QHBoxLayout()
            row.setSpacing(16)
            row.addWidget(IconTile(icon, 44))
            col = QVBoxLayout()
            col.setSpacing(1)
            col.addWidget(label(title, "h3"))
            col.addWidget(label(desc, "muted"))
            row.addLayout(col, 1)
            lay.addLayout(row)
            lay.addSpacing(16)
        lay.addStretch(1)
        lay.addWidget(label("Click Next to continue.", "dim"))
        return w

    def _page_license(self) -> QWidget:
        w, lay = _page()
        lay.addSpacing(6)
        lay.addWidget(label("License Agreement", "h2"))
        lay.addSpacing(6)
        lay.addWidget(label("Please review the terms below before continuing.", "muted"))
        lay.addSpacing(18)
        text = QTextEdit()
        text.setReadOnly(True)
        text.setPlainText(config.LICENSE_TEXT)
        lay.addWidget(text, 1)
        lay.addSpacing(14)
        self.chk_accept = CheckBox("I accept the terms of the agreement")
        self.chk_accept.toggled.connect(lambda _: self._sync_nav())
        lay.addWidget(self.chk_accept)
        return w

    def _page_location(self) -> QWidget:
        w, lay = _page()
        lay.addSpacing(6)
        lay.addWidget(label("Choose Install Location", "h2"))
        lay.addSpacing(6)
        lay.addWidget(label(f"{config.APP_NAME} will be installed in the folder below.", "muted"))
        lay.addSpacing(24)
        lay.addWidget(label("Destination folder", "dim"))
        lay.addSpacing(6)

        row = QHBoxLayout()
        row.setSpacing(10)
        self.path_edit = QLineEdit(str(config.default_install_dir()))
        self.path_edit.setCursorPosition(0)
        self.path_edit.textChanged.connect(self._validate_path)
        browse = button("Browse…", "secondary", "folder")
        browse.clicked.connect(self._browse)
        row.addWidget(self.path_edit, 1)
        row.addWidget(browse)
        lay.addLayout(row)
        lay.addSpacing(8)
        self.path_error = label("", "error", wrap=True)
        self.path_error.setMinimumHeight(18)
        lay.addWidget(self.path_error)
        lay.addSpacing(10)

        tiles = QHBoxLayout()
        tiles.setSpacing(12)
        t1, v1 = _info_tile("Space required")
        v1.setText(f"≈ {config.ESTIMATED_SIZE_MB} MB")
        t2, self.space_free = _info_tile("Space available")
        tiles.addWidget(t1)
        tiles.addWidget(t2)
        lay.addLayout(tiles)
        lay.addSpacing(22)
        self.chk_shortcut = CheckBox("Create a desktop shortcut")
        self.chk_shortcut.setChecked(True)
        lay.addWidget(self.chk_shortcut)
        lay.addStretch(1)
        return w

    def _page_install(self) -> QWidget:
        w, lay = _page()
        lay.addSpacing(6)
        lay.addWidget(label(f"Installing {config.APP_NAME}", "h2"))
        lay.addSpacing(6)
        lay.addWidget(label(f"Please wait while Setup installs {config.APP_FULL_NAME} on your computer.",
                            "muted", wrap=True))
        lay.addStretch(1)

        row = QHBoxLayout()
        self.percent = label("0%", "bigPercent")
        self.step_label = label(f"Step 1 of {len(STAGES)}", "dim")
        row.addWidget(self.percent)
        row.addStretch(1)
        row.addWidget(self.step_label, 0, Qt.AlignBottom)
        lay.addLayout(row)
        lay.addSpacing(8)
        self.bar = GradientProgress(14)
        lay.addWidget(self.bar)
        lay.addSpacing(16)
        self.stage_label = label(STAGES[0][0], "h3")
        self.detail_label = label(STAGES[0][1], "muted")
        lay.addWidget(self.stage_label)
        lay.addSpacing(2)
        lay.addWidget(self.detail_label)
        lay.addStretch(1)

        tip = card()
        tl = QHBoxLayout(tip)
        tl.setContentsMargins(14, 10, 16, 10)
        tl.setSpacing(12)
        tl.addWidget(IconTile("bolt", 30))
        tl.addWidget(label(TIPS[0], "muted", wrap=True), 1)
        lay.addWidget(tip)
        return w

    def _page_finish(self) -> QWidget:
        w, lay = _page()
        lay.addStretch(2)
        self.success = SuccessMark(112)
        lay.addWidget(self.success, 0, Qt.AlignHCenter)
        lay.addSpacing(22)
        title = label("You're all set", "h1")
        title.setAlignment(Qt.AlignCenter)
        lay.addWidget(title)
        lay.addSpacing(8)
        self.finish_text = label(f"{config.APP_FULL_NAME} was installed successfully.", "muted", wrap=True)
        self.finish_text.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.finish_text)
        lay.addSpacing(4)
        self.finish_path = label("", "dim", wrap=True)
        self.finish_path.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.finish_path)
        lay.addSpacing(26)
        self.chk_launch = CheckBox(f"Launch {config.APP_NAME} now")
        self.chk_launch.setChecked(True)
        lay.addWidget(self.chk_launch, 0, Qt.AlignHCenter)
        lay.addStretch(3)
        return w

    
    def _go(self, index: int) -> None:
        self.stack.fade_to(index)
        self.steps.setCurrent(len(STEPS) if index == P_FINISH else index)
        self._sync_nav()

    def _sync_nav(self) -> None:
        i = self.stack.currentIndex() if hasattr(self, "stack") else 0
        self.btn_back.setVisible(i in (P_LICENSE, P_LOCATION) or (i == P_INSTALL and not self._running))
        self.btn_cancel.setVisible(i != P_FINISH)
        self.btn_next.setEnabled(True)
        self.btn_next.setText("Next")
        if i == P_LICENSE:
            self.btn_next.setEnabled(self.chk_accept.isChecked())
        elif i == P_LOCATION:
            self.btn_next.setText("Install")
            self.btn_next.setEnabled(self._path_ok)
        elif i == P_INSTALL:
            self.btn_next.setText("Installing…" if self._running else "Retry")
            self.btn_next.setEnabled(not self._running)
        elif i == P_FINISH:
            self.btn_next.setText("Finish")

    def _back(self) -> None:
        self._go(self.stack.currentIndex() - 1)

    def _next(self) -> None:
        i = self.stack.currentIndex()
        if i == P_LOCATION or (i == P_INSTALL and not self._running):      
            self._start_install()
        elif i == P_FINISH:
            self.install_finished.emit(self.chk_launch.isChecked())
        else:
            self._go(i + 1)

    
    _path_ok = False

    def _browse(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self, "Choose install folder", self.path_edit.text())
        if chosen:
            p = Path(chosen)
            if p.name.lower() != config.APP_NAME.lower():
                p = p / config.APP_NAME
            self.path_edit.setText(str(p))
            self.path_edit.setCursorPosition(0)

    def _validate_path(self) -> None:
        text = self.path_edit.text().strip()
        error = ""
        free = None
        path = Path(text).expanduser() if text else None
        if not path or not path.is_absolute():
            error = "Enter a full folder path."
        elif path.exists() and not path.is_dir():
            error = "That path is a file, not a folder."
        else:
            probe = path
            while not probe.exists() and probe != probe.parent:
                probe = probe.parent
            if not os.access(probe, os.W_OK):
                error = "You don't have permission to write to that location."
            else:
                free = shutil.disk_usage(probe).free
                if free < config.ESTIMATED_SIZE_MB * 1024 * 1024:
                    error = "There isn't enough free space on that drive."
        self.space_free.setText(_fmt_size(free) if free is not None else "—")
        self.path_error.setText(error)
        self._path_ok = not error
        self._sync_nav()

    
    def _start_install(self) -> None:
        path = Path(self.path_edit.text().strip()).expanduser()
        self._worker = InstallWorker(path, self.chk_shortcut.isChecked(), self)
        self._worker.progress.connect(self._on_progress)
        self._worker.stage.connect(self._on_stage)
        self._worker.detail.connect(self.detail_label.setText)
        self._worker.finished_ok.connect(self._on_worker_done)
        self._worker.failed.connect(self._on_failed)

        self._target = self._shown = 0.0
        self._worker_done = False
        self._running = True
        self.bar.setValue(0)
        self.percent.setText("0%")
        self.stage_label.setText(STAGES[0][0])
        self.stage_label.setStyleSheet("")
        self.detail_label.setText(STAGES[0][1])
        self.detail_label.setStyleSheet("")
        self._go(P_INSTALL)
        self._timer.start()
        self._worker.start()

    def _on_progress(self, value: float) -> None:
        self._target = value

    def _on_stage(self, index: int, title: str, subtitle: str) -> None:
        self.stage_label.setText(title)
        self.step_label.setText(f"Step {index + 1} of {len(STAGES)}")

    def _on_worker_done(self) -> None:
        self._worker_done = True
        self._target = 1.0

    def _on_failed(self, message: str) -> None:
        self._timer.stop()
        self._running = False
        self.stage_label.setText("Setup could not be completed")
        self.stage_label.setStyleSheet(f"color:{DANGER};")
        self.detail_label.setText(message)
        self._sync_nav()                                         

    def _tick(self) -> None:
        if self._shown < self._target:
            self._shown = min(self._target, self._shown + max((self._target - self._shown) * 0.10, 0.0008))
        self.bar.setValue(self._shown)
        self.percent.setText(f"{int(self._shown * 100)}%")
        if self._worker_done and self._shown >= 0.999:
            self._timer.stop()
            self.bar.setValue(1.0)
            self.percent.setText("100%")
            QTimer.singleShot(550, self._show_finish)

    def _show_finish(self) -> None:
        self._running = False
        self.finish_path.setText(self.path_edit.text().strip())
        self._go(P_FINISH)
        self.success.play()

    
    def finish_and_close(self) -> None:
        self._allow_close = True
        self.close()

    def closeEvent(self, e) -> None:
        if self._allow_close:
            e.accept()
            return
        if self.stack.currentIndex() == P_FINISH:                
            e.ignore()
            self.install_finished.emit(self.chk_launch.isChecked())
            return
        box = QMessageBox(self)
        box.setWindowTitle("Exit Setup")
        box.setText("Setup is not complete.\nIf you exit now, the launcher will not be installed.")
        box.setInformativeText("Exit anyway?")
        box.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        box.setDefaultButton(QMessageBox.No)
        if box.exec() != QMessageBox.Yes:
            e.ignore()
            return
        if self._worker and self._worker.isRunning():
            self._worker.requestInterruption()
            self._worker.wait(4000)
        e.accept()
