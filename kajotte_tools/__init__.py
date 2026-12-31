# -*- coding: utf-8 -*-
"""Kajotte Studio Tools (Python-colors).

Minimalist, zero-dependency ANSI terminal utilities for Python 3.10+:
    - Colors: 16 foreground and 16 background ANSI color constants.
    - Tokens: Standardized terminal status indicators.
    - Timer: Countdown timer with a real-time visual progress bar.
    - ProgressBar: Process progress bar for loops and batch operations.

Technical documentation: https://kajotte-studio.com/docs
Repository: https://github.com/Kajotte-studio/Python-colors
License: MIT
Author: Kajotte Studio (kajotte-studio.com)
"""

from __future__ import annotations

import ctypes
import os
import sys
import time
from ctypes import wintypes
from types import TracebackType

__all__ = ["Colors", "Tokens", "Timer", "ProgressBar"]

_STD_OUTPUT_HANDLE = -11
_ENABLE_VIRTUAL_TERMINAL_PROCESSING = 0x0004


def _enable_ansi_windows() -> None:
    """Enable ANSI/VT100 escape processing on Windows consoles.

    Uses the Win32 SetConsoleMode API directly via ctypes, avoiding
    subprocess calls and unwanted output on non-Windows platforms.
    """
    if os.name != "nt":
        return

    try:
        kernel32 = ctypes.WinDLL("kernel32")
        kernel32.GetStdHandle.argtypes = [wintypes.DWORD]
        kernel32.GetStdHandle.restype = wintypes.HANDLE
        kernel32.GetConsoleMode.argtypes = [
            wintypes.HANDLE,
            ctypes.POINTER(wintypes.DWORD),
        ]
        kernel32.GetConsoleMode.restype = wintypes.BOOL
        kernel32.SetConsoleMode.argtypes = [wintypes.HANDLE, wintypes.DWORD]
        kernel32.SetConsoleMode.restype = wintypes.BOOL

        handle = kernel32.GetStdHandle(wintypes.DWORD(_STD_OUTPUT_HANDLE))
        invalid_handle = wintypes.HANDLE(-1).value
        if handle in (None, 0, invalid_handle):
            return

        mode = wintypes.DWORD()
        if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            if not (mode.value & _ENABLE_VIRTUAL_TERMINAL_PROCESSING):
                kernel32.SetConsoleMode(
                    handle,
                    mode.value | _ENABLE_VIRTUAL_TERMINAL_PROCESSING,
                )
    except (AttributeError, OSError, ValueError):
        pass


_enable_ansi_windows()


class Colors:
    """ANSI escape sequences for 16 foreground and 16 background colors."""

    # Reset all formatting
    RESET = "\033[0m"

    # Text colors (Standard: 30-37)
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    # Text colors (Bright: 90-97)
    BR_BLACK = "\033[90m"
    BR_RED = "\033[91m"
    BR_GREEN = "\033[92m"
    BR_YELLOW = "\033[93m"
    BR_BLUE = "\033[94m"
    BR_MAGENTA = "\033[95m"
    BR_CYAN = "\033[96m"
    BR_WHITE = "\033[97m"

    # Background colors (Standard: 40-47)
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"

    # Background colors (Bright: 100-107)
    BG_BR_BLACK = "\033[100m"
    BG_BR_RED = "\033[101m"
    BG_BR_GREEN = "\033[102m"
    BG_BR_YELLOW = "\033[103m"
    BG_BR_BLUE = "\033[104m"
    BG_BR_MAGENTA = "\033[105m"
    BG_BR_CYAN = "\033[106m"
    BG_BR_WHITE = "\033[107m"

    @staticmethod
    def preview() -> None:
        """Print a visual preview of all 32 ANSI color constants."""
        print(f"\n{Colors.BLACK}Colors.BLACK{Colors.RESET}")
        print(f"{Colors.RED}Colors.RED{Colors.RESET}")
        print(f"{Colors.GREEN}Colors.GREEN{Colors.RESET}")
        print(f"{Colors.YELLOW}Colors.YELLOW{Colors.RESET}")
        print(f"{Colors.BLUE}Colors.BLUE{Colors.RESET}")
        print(f"{Colors.MAGENTA}Colors.MAGENTA{Colors.RESET}")
        print(f"{Colors.CYAN}Colors.CYAN{Colors.RESET}")
        print(f"{Colors.WHITE}Colors.WHITE{Colors.RESET}")

        print(f"\n{Colors.BR_BLACK}Colors.BR_BLACK{Colors.RESET}")
        print(f"{Colors.BR_RED}Colors.BR_RED{Colors.RESET}")
        print(f"{Colors.BR_GREEN}Colors.BR_GREEN{Colors.RESET}")
        print(f"{Colors.BR_YELLOW}Colors.BR_YELLOW{Colors.RESET}")
        print(f"{Colors.BR_BLUE}Colors.BR_BLUE{Colors.RESET}")
        print(f"{Colors.BR_MAGENTA}Colors.BR_MAGENTA{Colors.RESET}")
        print(f"{Colors.BR_CYAN}Colors.BR_CYAN{Colors.RESET}")
        print(f"{Colors.BR_WHITE}Colors.BR_WHITE{Colors.RESET}")

        print(f"\n{Colors.BG_BLACK}Colors.BG_BLACK{Colors.RESET}")
        print(f"{Colors.BG_RED}Colors.BG_RED{Colors.RESET}")
        print(f"{Colors.BG_GREEN}Colors.BG_GREEN{Colors.RESET}")
        print(f"{Colors.BG_YELLOW}Colors.BG_YELLOW{Colors.RESET}")
        print(f"{Colors.BG_BLUE}Colors.BG_BLUE{Colors.RESET}")
        print(f"{Colors.BG_MAGENTA}Colors.BG_MAGENTA{Colors.RESET}")
        print(f"{Colors.BG_CYAN}Colors.BG_CYAN{Colors.RESET}")
        print(f"{Colors.BG_WHITE}Colors.BG_WHITE{Colors.RESET}")

        print(f"\n{Colors.BG_BR_BLACK}Colors.BG_BR_BLACK{Colors.RESET}")
        print(f"{Colors.BG_BR_RED}Colors.BG_BR_RED{Colors.RESET}")
        print(f"{Colors.BG_BR_GREEN}Colors.BG_BR_GREEN{Colors.RESET}")
        print(f"{Colors.BG_BR_YELLOW}Colors.BG_BR_YELLOW{Colors.RESET}")
        print(f"{Colors.BG_BR_BLUE}Colors.BG_BR_BLUE{Colors.RESET}")
        print(f"{Colors.BG_BR_MAGENTA}Colors.BG_BR_MAGENTA{Colors.RESET}")
        print(f"{Colors.BG_BR_CYAN}Colors.BG_BR_CYAN{Colors.RESET}")
        print(f"{Colors.BG_BR_WHITE}Colors.BG_BR_WHITE{Colors.RESET}\n")


class Tokens:
    """Standardized terminal status indicators."""

    SUCCESS = f"{Colors.GREEN}[✓]{Colors.RESET}"
    ERROR = f"{Colors.RED}[✗]{Colors.RESET}"
    INFO = f"{Colors.BLUE}[i]{Colors.RESET}"
    WARN = f"{Colors.YELLOW}[!]{Colors.RESET}"

    @staticmethod
    def list_tokens() -> None:
        """Print an overview of all available status tokens."""
        print(f"\n{Tokens.SUCCESS} Operation successful")
        print(f"{Tokens.ERROR} An error occurred")
        print(f"{Tokens.INFO} System information")
        print(f"{Tokens.WARN} Warning message\n")


class Timer:
    """Countdown timer displaying a visual ANSI progress bar.

    Args:
        task: Label describing the timed session.
        seconds: Duration in seconds (negative values are clamped to 0).
        width: Character width of the progress bar (minimum 1).
    """

    def __init__(self, task: str, seconds: int, width: int = 20) -> None:
        self.task = task
        self.total = max(0, seconds)
        self.width = max(1, width)

    def start(self) -> None:
        """Start the countdown and update the progress bar every second."""
        print(f"{Colors.BR_CYAN}Starting session: {self.task}{Colors.RESET}")

        if self.total == 0:
            bar = "█" * self.width
            sys.stdout.write(
                f"\r{bar} {Colors.BR_GREEN}100.0%{Colors.RESET}"
                " | Remaining: 0s\033[K"
            )
            sys.stdout.flush()
        else:
            start_time = time.monotonic()
            try:
                for i in range(self.total + 1):
                    percent = (i / self.total) * 100
                    filled = min(self.width, int(self.width * percent / 100))
                    bar = "█" * filled + "░" * (self.width - filled)
                    bar_color = Colors.BR_RED if percent < 30 else Colors.BR_GREEN

                    sys.stdout.write(
                        f"\r{bar} {bar_color}{percent:>5.1f}%{Colors.RESET}"
                        f" | Remaining: {self.total - i}s\033[K"
                    )
                    sys.stdout.flush()

                    if i < self.total:
                        sleep_for = (start_time + i + 1) - time.monotonic()
                        if sleep_for > 0:
                            time.sleep(sleep_for)
            except KeyboardInterrupt:
                sys.stdout.write(f"\n{Tokens.WARN} Cancelled: {self.task}\n")
                sys.stdout.flush()
                raise

        print(
            f"\n{Colors.BG_BR_GREEN}{Colors.BLACK}"
            f" COMPLETED: {self.task} {Colors.RESET}"
        )


class ProgressBar:
    """Visual ANSI progress bar for loops, file scans, and batch jobs.

    Supports both manual start/update/finish calls and context-manager
    usage via ``with ProgressBar(total, task="...") as bar:``.

    Args:
        total: Total number of items to process (negative clamped to 0).
        task: Label describing the running operation.
        width: Character width of the progress bar (minimum 1).
    """

    def __init__(
        self,
        total: int,
        task: str = "Processing",
        width: int = 20,
    ) -> None:
        self.total = max(0, total)
        self.task = task
        self.width = max(1, width)
        self.current = 0
        self._finished = False
        self._last_render = 0.0
        self._start_time = 0.0

    def __enter__(self) -> ProgressBar:
        self.start()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        if exc_type is not None:
            if not self._finished:
                is_cancel = exc_type is KeyboardInterrupt
                token = Tokens.WARN if is_cancel else Tokens.ERROR
                label = "Cancelled" if is_cancel else "Interrupted"
                sys.stdout.write(f"\n{token} {label}: {self.task}\n")
                sys.stdout.flush()
                self._finished = True
        else:
            self.finish()

    def start(self) -> None:
        """Initialize timing state, print header, and render 0% state."""
        self.current = 0
        self._finished = False
        self._last_render = 0.0
        self._start_time = time.monotonic()
        print(f"{Colors.BR_CYAN}{self.task}{Colors.RESET}")
        self._render(force=True)

    def update(self, step: int = 1, detail: str = "") -> None:
        """Advance progress by ``step`` items and refresh the bar.

        Screen redraws are throttled to ~20 Hz to keep tight loops fast.

        Args:
            step: Number of completed items to add (negative clamped to 0).
            detail: Optional short label (for example, current file name).
        """
        if self._finished:
            return
        if self._start_time == 0.0:
            self.start()

        self.current = min(self.current + max(0, step), self.total)
        self._render(detail=detail, force=self.current >= self.total)

    def _render(self, detail: str = "", force: bool = False) -> None:
        """Write the updated progress bar line to stdout."""
        now = time.monotonic()
        if not force and (now - self._last_render) < 0.05:
            return
        self._last_render = now

        percent = 100.0 if self.total == 0 else (self.current / self.total) * 100
        filled = min(self.width, int(self.width * percent / 100))
        bar = "█" * filled + "░" * (self.width - filled)
        bar_color = Colors.BR_RED if percent < 30 else Colors.BR_GREEN

        clean_detail = detail.replace("\r", " ").replace("\n", " ")
        if len(clean_detail) > 40:
            clean_detail = "..." + clean_detail[-37:]
        suffix = f" | {clean_detail}" if clean_detail else ""

        sys.stdout.write(
            f"\r{bar} {bar_color}{percent:>5.1f}%{Colors.RESET}"
            f" ({self.current}/{self.total}){suffix}\033[K"
        )
        sys.stdout.flush()

    def finish(self, message: str | None = None) -> None:
        """Finalize the bar output and print a completion summary.

        Args:
            message: Optional custom completion text. Defaults to task name
                with total elapsed time in seconds.
        """
        if self._finished:
            return
        if self.total > 0:
            self._render(force=True)
        elapsed = time.monotonic() - self._start_time if self._start_time else 0.0
        self._finished = True
        label = message if message is not None else f"{self.task} ({elapsed:.2f}s)"
        sys.stdout.write(f"\n{Tokens.SUCCESS} {label}\n")
        sys.stdout.flush()


if __name__ == "__main__":
    print(f"{Colors.BG_BR_RED}{Colors.WHITE} PALETTE TEST {Colors.RESET}")
    print(f"{Colors.GREEN}Standard Green (32){Colors.RESET}")
    print(f"{Colors.BR_BLUE}Bright Blue (94){Colors.RESET}")
    print(f"{Colors.BG_YELLOW}{Colors.BLACK} Yellow Background (43) {Colors.RESET}")

    Tokens.list_tokens()

    sample_items = [f"module_{i}.py" for i in range(1, 21)]
    with ProgressBar(len(sample_items), task="Checking sample files") as progress:
        for item in sample_items:
            time.sleep(0.03)
            progress.update(1, detail=item)
