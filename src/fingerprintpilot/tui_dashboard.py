"""
TUI Dashboard Module - Terminal User Interface for privacy visualization
终端可视化仪表盘模块

Features:
- Color-coded privacy score display
- Interactive dimension analysis
- Real-time progress indicators
- Multiple view modes
"""

import os
import sys
import time
from typing import Any, Dict, List, Optional


class TUIDashboard:
    """Terminal User Interface for displaying privacy analysis results."""

    # ANSI color codes
    COLORS = {
        "reset": "\033[0m",
        "bold": "\033[1m",
        "dim": "\033[2m",
        "red": "\033[31m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "blue": "\033[34m",
        "magenta": "\033[35m",
        "cyan": "\033[36m",
        "white": "\033[37m",
        "bg_red": "\033[41m",
        "bg_green": "\033[42m",
        "bg_yellow": "\033[43m",
        "bg_blue": "\033[44m",
        "bg_magenta": "\033[45m",
        "bg_cyan": "\033[46m",
        "bg_white": "\033[47m",
        "gray": "\033[90m",
    }

    # Box drawing characters
    BOX = {
        "tl": "┌", "tr": "┐", "bl": "└", "br": "┘",
        "h": "─", "v": "│", "lt": "├", "rt": "┤",
        "tt": "┬", "bt": "┴", "cross": "┼",
    }

    # Emoji fallbacks for terminals without emoji support
    EMOJIS = {
        "shield": "🛡️",
        "warning": "⚠️",
        "check": "✅",
        "cross_mark": "❌",
        "info": "ℹ️",
        "fingerprint": "🔍",
        "chart": "📊",
        "lock": "🔒",
        "unlock": "🔓",
        "star": "⭐",
        "fire": "🔥",
        "target": "🎯",
        "rocket": "🚀",
        "brain": "🧠",
        "eye": "👁️",
        "key": "🔑",
        "tool": "🛠️",
        "bulb": "💡",
        "clock": "🕐",
        "globe": "🌐",
        "cpu": "💻",
        "screen": "🖥️",
        "font": "🔤",
        "audio": "🔊",
        "webgl": "🎮",
        "network": "📡",
        "storage": "💾",
        "media": "📷",
        "battery": "🔋",
        "math": "🔢",
        "timing": "⏱️",
        "features": "🔧",
        "system": "⚙️",
    }

    def __init__(self, privacy_scores: Dict[str, Any], fingerprint_data: Optional[Dict[str, Any]] = None):
        """Initialize the TUI dashboard.

        Args:
            privacy_scores: Calculated privacy scores and assessments.
            fingerprint_data: Optional raw fingerprint data for detailed view.
        """
        self.scores = privacy_scores
        self.data = fingerprint_data or {}
        self.term_width = self._get_terminal_width()
        self.use_color = self._supports_color()
        self.use_emoji = self._supports_emoji()

    def render(self, mode: str = "dashboard") -> str:
        """Render the TUI dashboard.

        Args:
            mode: Display mode - 'dashboard', 'detailed', 'compact', 'risks', 'json'.

        Returns:
            The rendered dashboard as a string.
        """
        renderers = {
            "dashboard": self._render_dashboard,
            "detailed": self._render_detailed,
            "compact": self._render_compact,
            "risks": self._render_risks_only,
        }

        renderer = renderers.get(mode, self._render_dashboard)
        return renderer()

    def _c(self, text: str, color: str) -> str:
        """Apply color to text if supported."""
        if self.use_color:
            return f"{self.COLORS.get(color, '')}{text}{self.COLORS['reset']}"
        return text

    def _get_terminal_width(self) -> int:
        """Get terminal width."""
        try:
            return os.get_terminal_size().columns
        except OSError:
            return 80

    def _supports_color(self) -> bool:
        """Check if terminal supports color."""
        if os.environ.get("NO_COLOR"):
            return False
        if not hasattr(sys.stdout, "isatty"):
            return True  # Assume color support
        return True

    def _supports_emoji(self) -> bool:
        """Check if terminal likely supports emoji."""
        lang = os.environ.get("LANG", "")
        term = os.environ.get("TERM", "")
        if "UTF-8" in lang or "utf8" in lang.lower():
            return True
        if term in ("xterm-256color", "screen-256color", "tmux-256color"):
            return True
        return False

    def _e(self, name: str) -> str:
        """Get emoji or fallback text."""
        if self.use_emoji:
            return self.EMOJIS.get(name, "?")
        fallbacks = {
            "shield": "[SHIELD]", "warning": "[!]", "check": "[OK]",
            "cross_mark": "[X]", "info": "[i]", "fingerprint": "[FP]",
            "chart": "[CHART]", "lock": "[LOCK]", "unlock": "[UNLOCK]",
            "star": "[*]", "fire": "[!!]", "target": "[>]",
            "rocket": "[>>]", "brain": "[AI]", "eye": "[EYE]",
            "key": "[KEY]", "tool": "[TOOL]", "bulb": "[?]",
        }
        return fallbacks.get(name, "[?]")

    def _render_score_bar(self, score: int, width: int = 30) -> str:
        """Render a colored progress bar for a score."""
        filled = int(score / 100 * width)
        empty = width - filled

        if score >= 80:
            bar_color = "green"
            fill_char = "█"
        elif score >= 60:
            bar_color = "yellow"
            fill_char = "█"
        elif score >= 40:
            bar_color = "yellow"
            fill_char = "▓"
        else:
            bar_color = "red"
            fill_char = "▓"

        bar = self._c(fill_char * filled, bar_color) + self._c("░" * empty, "gray")
        return bar

    def _render_box(self, title: str, content: List[str], width: Optional[int] = None) -> str:
        """Render content inside a box."""
        w = width or min(self.term_width - 4, 80)
        lines = []

        # Top border
        lines.append(self._c(f"{self.BOX['tl']}{self.BOX['h'] * w}{self.BOX['tr']}", "cyan"))

        # Title
        title_padding = w - len(title) - 2
        if title_padding > 0:
            lines.append(
                self._c(self.BOX['v'], "cyan") +
                " " +
                self._c(title, "bold") +
                " " * title_padding +
                " " +
                self._c(self.BOX['v'], "cyan")
            )

        # Separator
        lines.append(self._c(f"{self.BOX['lt']}{self.BOX['h'] * w}{self.BOX['rt']}", "cyan"))

        # Content
        for line in content:
            # Truncate if too long
            display_line = line[:w - 2] if len(line) > w - 2 else line
            padding = w - len(display_line) - 2
            lines.append(
                self._c(self.BOX['v'], "cyan") +
                " " + display_line + " " * max(0, padding) + " " +
                self._c(self.BOX['v'], "cyan")
            )

        # Bottom border
        lines.append(self._c(f"{self.BOX['bl']}{self.BOX['h'] * w}{self.BOX['br']}", "cyan"))

        return "\n".join(lines)

    def _render_dashboard(self) -> str:
        """Render the main dashboard view."""
        lines = []
        scores = self.scores
        overall = scores.get("overall_score", 0)
        grade = scores.get("overall_grade", "N/A")

        # Title
        lines.append("")
        lines.append(self._c("  ╔══════════════════════════════════════════════════════════╗", "cyan"))
        lines.append(self._c("  ║", "cyan") + self._c("        🔍 FingerprintPilot - Privacy Dashboard        ", "bold") + self._c("║", "cyan"))
        lines.append(self._c("  ╚══════════════════════════════════════════════════════════╝", "cyan"))
        lines.append("")

        # Score card
        score_color = "green" if overall >= 80 else "yellow" if overall >= 60 else "red"
        lines.append(self._c(f"  {self._e('shield')} Privacy Score: ", "white") + self._c(f"{overall}/100", "bold") + self._c(f" (Grade: {grade})", score_color))
        lines.append(f"  {self._render_score_bar(overall)}")
        lines.append("")

        # Summary
        summary = scores.get("summary", "")
        if summary:
            for s_line in summary.split("\n"):
                lines.append(f"  {self._c(s_line, 'dim')}")
            lines.append("")

        # Dimension scores
        lines.append(self._c(f"  {self._e('chart')} Dimension Analysis", "bold"))
        lines.append("")

        dim_scores = scores.get("dimension_scores", {})
        dim_emojis = {
            "canvas_fingerprint": "🎨", "webgl_info": "🎮", "audio_fingerprint": "🔊",
            "font_detection": "🔤", "screen_properties": "🖥️", "hardware_info": "💻",
            "locale_info": "🌐", "network_info": "📡", "storage_api_check": "💾",
            "browser_features": "🔧", "math_fingerprint": "🔢", "timing_fingerprint": "⏱️",
            "media_device_info": "📷", "battery_info": "🔋", "system_info": "⚙️",
        }

        for dim_name, dim_data in dim_scores.items():
            score = dim_data.get("score", 0)
            risk = dim_data.get("risk_level", "unknown")
            display_name = dim_name.replace("_", " ").title()

            # Emoji
            emoji = dim_emojis.get(dim_name, "📋")
            if not self.use_emoji:
                emoji = ""

            # Risk indicator
            risk_indicators = {
                "critical": self._c("●", "red"),
                "high": self._c("●", "yellow"),
                "medium": self._c("●", "yellow"),
                "low": self._c("●", "green"),
                "none": self._c("●", "gray"),
            }
            risk_ind = risk_indicators.get(risk, self._c("●", "gray"))

            # Format line
            name_width = 22
            name_display = f"{emoji} {display_name}" if emoji else display_name
            name_padded = name_display.ljust(name_width)[:name_width]

            score_str = f"{score:3d}/100"
            bar = self._render_score_bar(score, width=15)

            lines.append(f"  {risk_ind} {name_padded} {self._c(score_str, 'bold')} {bar}")

        lines.append("")

        # Quick risk summary
        risk_assessment = scores.get("risk_assessment", {})
        total_risks = sum(len(v) for v in risk_assessment.values())
        critical = len(risk_assessment.get("critical", []))
        high = len(risk_assessment.get("high", []))
        medium = len(risk_assessment.get("medium", []))

        lines.append(self._c(f"  {self._e('warning')} Risk Summary", "bold"))
        lines.append("")
        lines.append(f"  Total risks: {total_risks}")
        if critical > 0:
            lines.append(f"  {self._c(f'  🔴 Critical: {critical}', 'red')}")
        if high > 0:
            lines.append(f"  {self._c(f'  🟠 High: {high}', 'yellow')}")
        if medium > 0:
            lines.append(f"  {self._c(f'  🟡 Medium: {medium}', 'yellow')}")
        if total_risks == 0:
            lines.append(f"  {self._c('  ✅ No significant risks detected', 'green')}")

        lines.append("")
        lines.append(self._c("  ──────────────────────────────────────────────────────", "gray"))
        lines.append(self._c("  FingerprintPilot v1.0.0 | github.com/gitstq/FingerprintPilot", "dim"))

        return "\n".join(lines)

    def _render_detailed(self) -> str:
        """Render detailed view with all information."""
        lines = []
        lines.append(self._render_dashboard())
        lines.append("")

        # Detailed risk assessment
        risk_assessment = self.scores.get("risk_assessment", {})
        lines.append(self._c(f"  {self._e('target')} Detailed Risk Assessment", "bold"))
        lines.append("")

        for level in ["critical", "high", "medium", "low", "info"]:
            risks = risk_assessment.get(level, [])
            if risks:
                level_colors = {
                    "critical": "red", "high": "yellow",
                    "medium": "yellow", "low": "green", "info": "cyan"
                }
                lines.append(self._c(f"  ┌─ {level.upper()} RISKS ─", level_colors.get(level, "white")))
                for risk in risks:
                    lines.append(f"  │ {self._c(risk.get('category', ''), 'bold')} (CVSS: {risk.get('cvss_score', 'N/A')})")
                    lines.append(f"  │   {risk.get('description', '')}")
                    lines.append(f"  │   Impact: {risk.get('impact', '')}")
                    lines.append(f"  │")
                lines.append(self._c(f"  └{'─' * 50}", level_colors.get(level, "white")))
                lines.append("")

        # Recommendations
        recommendations = self.scores.get("recommendations", [])
        if recommendations:
            lines.append(self._c(f"  {self._e('bulb')} Recommendations", "bold"))
            lines.append("")

            for i, rec in enumerate(recommendations, 1):
                priority = rec.get("priority", "low")
                priority_colors = {"critical": "red", "high": "yellow", "medium": "yellow", "low": "green"}
                lines.append(self._c(f"  {i}. [{priority.upper()}] {rec.get('category', '')}", priority_colors.get(priority, "white")))
                lines.append(f"     Action: {rec.get('action', '')}")
                lines.append(f"     {rec.get('detail', '')}")
                lines.append(f"     Tools: {rec.get('tools', '')}")
                lines.append("")

        return "\n".join(lines)

    def _render_compact(self) -> str:
        """Render a compact single-line summary."""
        scores = self.scores
        overall = scores.get("overall_score", 0)
        grade = scores.get("overall_grade", "N/A")

        risk_assessment = scores.get("risk_assessment", {})
        total_risks = sum(len(v) for v in risk_assessment.values())
        high_risks = len(risk_assessment.get("high", [])) + len(risk_assessment.get("critical", []))

        score_color = "green" if overall >= 80 else "yellow" if overall >= 60 else "red"
        risk_text = f"{high_risks} high" if high_risks > 0 else "low risk"

        return (
            f"FingerprintPilot | "
            f"Score: {self._c(str(overall), score_color)}/100 "
            f"({self._c(grade, score_color)}) | "
            f"Risks: {total_risks} ({risk_text})"
        )

    def _render_risks_only(self) -> str:
        """Render only the risk assessment section."""
        lines = []
        lines.append(self._c(f"  {self._e('warning')} Privacy Risk Assessment", "bold"))
        lines.append("")

        risk_assessment = self.scores.get("risk_assessment", {})
        has_risks = False

        for level in ["critical", "high", "medium", "low", "info"]:
            risks = risk_assessment.get(level, [])
            if risks:
                has_risks = True
                level_colors = {
                    "critical": "red", "high": "yellow",
                    "medium": "yellow", "low": "green", "info": "cyan"
                }
                color = level_colors.get(level, "white")

                lines.append(self._c(f"  ╔══ {level.upper()} ══", color))
                for risk in risks:
                    lines.append(self._c(f"  ║ {risk.get('category', '')}", "bold"))
                    lines.append(f"  ║   {risk.get('description', '')}")
                    lines.append(f"  ║   CVSS: {risk.get('cvss_score', 'N/A')} | {risk.get('impact', '')}")
                    lines.append(self._c(f"  ║", color))
                lines.append(self._c(f"  ╚{'═' * 50}", color))
                lines.append("")

        if not has_risks:
            lines.append(self._c("  ✅ No significant privacy risks detected!", "green"))
            lines.append("")

        return "\n".join(lines)

    def animate_scan(self, steps: int = 15) -> None:
        """Display an animated scanning effect.

        Args:
            steps: Number of animation steps.
        """
        if not self.use_color:
            return

        dimensions = [
            "Canvas Fingerprint", "WebGL Renderer", "Audio Context",
            "Screen Properties", "Hardware Info", "Locale Settings",
            "Network Info", "Storage APIs", "Font Detection",
            "Browser Features", "Math Precision", "Clock Timing",
            "Media Devices", "Battery Status", "System Info",
        ]

        spinner_chars = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]

        try:
            for i in range(min(steps, len(dimensions))):
                dim = dimensions[i] if i < len(dimensions) else "Unknown"
                spinner = spinner_chars[i % len(spinner_chars)]
                progress = (i + 1) / steps

                filled = int(progress * 30)
                bar = "█" * filled + "░" * (30 - filled)

                # Clear line and write
                sys.stdout.write(f"\r  {self._c(spinner, 'cyan')} Scanning: {self._c(dim, 'bold')} [{self._c(bar, 'green')}] {int(progress * 100)}%")
                sys.stdout.flush()
                time.sleep(0.15)

            # Complete
            sys.stdout.write(f"\r  {self._c('✅', 'green')} Scan complete!{' ' * 40}\n")
            sys.stdout.flush()
        except (KeyboardInterrupt, IOError):
            pass
