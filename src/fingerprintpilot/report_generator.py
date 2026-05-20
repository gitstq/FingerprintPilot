"""
Report Generator Module - Multi-format privacy report generation
多格式隐私报告生成模块

Supports output formats:
- JSON (structured data)
- Markdown (human-readable)
- HTML (visual report with styling)
- Text (plain text summary)
"""

import json
import os
from datetime import datetime, timezone
from typing import Any, Dict, Optional


class ReportGenerator:
    """Generate privacy analysis reports in multiple formats."""

    def __init__(
        self,
        fingerprint_data: Dict[str, Any],
        privacy_scores: Dict[str, Any],
        config: Optional[Dict[str, Any]] = None,
    ):
        """Initialize the report generator.

        Args:
            fingerprint_data: Collected fingerprint data.
            privacy_scores: Calculated privacy scores and assessments.
            config: Optional configuration for report generation.
        """
        self.fingerprint_data = fingerprint_data
        self.privacy_scores = privacy_scores
        self.config = config or {}
        self.report_timestamp = datetime.now(timezone.utc).isoformat()

    def generate(self, format_type: str = "markdown", output_path: Optional[str] = None) -> str:
        """Generate a report in the specified format.

        Args:
            format_type: Output format - 'json', 'markdown', 'html', or 'text'.
            output_path: Optional file path to save the report.

        Returns:
            The generated report as a string.
        """
        generators = {
            "json": self._generate_json,
            "markdown": self._generate_markdown,
            "html": self._generate_html,
            "text": self._generate_text,
        }

        generator = generators.get(format_type.lower())
        if not generator:
            raise ValueError(f"Unsupported format: {format_type}. Supported: {list(generators.keys())}")

        report = generator()

        if output_path:
            os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(report)

        return report

    def _generate_json(self) -> str:
        """Generate JSON format report."""
        report = {
            "report_metadata": {
                "generator": "FingerprintPilot",
                "version": "1.0.0",
                "timestamp": self.report_timestamp,
                "format": "json",
            },
            "fingerprint_data": self.fingerprint_data,
            "privacy_analysis": self.privacy_scores,
        }
        return json.dumps(report, indent=2, ensure_ascii=False, default=str)

    def _generate_markdown(self) -> str:
        """Generate Markdown format report."""
        lines = []
        scores = self.privacy_scores

        # Header
        lines.append("# 🔍 FingerprintPilot - Browser Privacy Analysis Report")
        lines.append("")
        lines.append(f"> Generated: {self.report_timestamp} | FingerprintPilot v1.0.0")
        lines.append("")

        # Overall Score
        overall = scores.get("overall_score", 0)
        grade = scores.get("overall_grade", "N/A")
        lines.append("---")
        lines.append("")
        lines.append("## 📊 Overall Privacy Score")
        lines.append("")
        lines.append(f"| Metric | Value |")
        lines.append(f"|--------|-------|")
        lines.append(f"| **Privacy Grade** | **{grade}** |")
        lines.append(f"| **Score** | **{overall}/100** |")

        # Score bar
        filled = overall // 5
        empty = 20 - filled
        bar = "█" * filled + "░" * empty
        lines.append(f"| **Visual** | `{bar}` |")
        lines.append("")

        # Summary
        summary = scores.get("summary", "")
        if summary:
            lines.append(f"> {summary}")
            lines.append("")

        # Dimension Scores
        lines.append("---")
        lines.append("")
        lines.append("## 📋 Dimension Analysis")
        lines.append("")

        dim_scores = scores.get("dimension_scores", {})
        lines.append("| Dimension | Score | Risk Level | Detail |")
        lines.append("|-----------|-------|------------|--------|")

        for dim_name, dim_data in dim_scores.items():
            score = dim_data.get("score", 0)
            risk = dim_data.get("risk_level", "unknown")
            detail = dim_data.get("detail", "N/A")
            risk_emoji = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢", "none": "⚪"}.get(risk, "❓")
            display_name = dim_name.replace("_", " ").title()
            lines.append(f"| {display_name} | {score}/100 | {risk_emoji} {risk} | {detail[:50]} |")

        lines.append("")

        # Risk Assessment
        lines.append("---")
        lines.append("")
        lines.append("## ⚠️ Risk Assessment")
        lines.append("")

        risk_assessment = scores.get("risk_assessment", {})
        for level in ["critical", "high", "medium", "low", "info"]:
            risks = risk_assessment.get(level, [])
            if risks:
                level_emoji = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢", "info": "ℹ️"}.get(level, "")
                lines.append(f"### {level_emoji} {level.title()} Risks")
                lines.append("")
                for risk in risks:
                    lines.append(f"**{risk.get('category', 'Unknown')}** (CVSS: {risk.get('cvss_score', 'N/A')})")
                    lines.append(f"- {risk.get('description', 'No description')}")
                    lines.append(f"- Impact: {risk.get('impact', 'Unknown')}")
                    lines.append("")

        # Recommendations
        lines.append("---")
        lines.append("")
        lines.append("## 💡 Recommendations")
        lines.append("")

        recommendations = scores.get("recommendations", [])
        for i, rec in enumerate(recommendations, 1):
            priority = rec.get("priority", "low")
            priority_emoji = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢"}.get(priority, "⚪")
            lines.append(f"### {i}. {priority_emoji} {rec.get('category', 'Unknown')}")
            lines.append("")
            lines.append(f"**Action:** {rec.get('action', 'No action')}")
            lines.append(f"")
            lines.append(f"**Detail:** {rec.get('detail', 'No detail')}")
            lines.append(f"")
            lines.append(f"**Tools:** `{rec.get('tools', 'N/A')}`")
            lines.append("")

        # Fingerprint Hash
        lines.append("---")
        lines.append("")
        lines.append("## 🔑 Fingerprint Hashes")
        lines.append("")

        dim_scores_data = scores.get("dimension_scores", {})
        for dim_name, dim_data in dim_scores_data.items():
            h = dim_data.get("hash")
            if h:
                display_name = dim_name.replace("_", " ").title()
                lines.append(f"- **{display_name}**: `{h}`")
        lines.append("")

        # Footer
        lines.append("---")
        lines.append("")
        lines.append("*Report generated by [FingerprintPilot](https://github.com/gitstq/FingerprintPilot) - Lightweight Browser Fingerprint Analysis & Privacy Detection Engine*")
        lines.append("")

        return "\n".join(lines)

    def _generate_html(self) -> str:
        """Generate HTML format report with styling."""
        scores = self.privacy_scores
        overall = scores.get("overall_score", 0)
        grade = scores.get("overall_grade", "N/A")

        # Determine color scheme based on score
        if overall >= 80:
            primary_color = "#10b981"
            bg_color = "#ecfdf5"
        elif overall >= 60:
            primary_color = "#f59e0b"
            bg_color = "#fffbeb"
        elif overall >= 40:
            primary_color = "#f97316"
            bg_color = "#fff7ed"
        else:
            primary_color = "#ef4444"
            bg_color = "#fef2f2"

        # Build dimension rows
        dim_rows = ""
        dim_scores = scores.get("dimension_scores", {})
        for dim_name, dim_data in dim_scores.items():
            score = dim_data.get("score", 0)
            risk = dim_data.get("risk_level", "unknown")
            detail = dim_data.get("detail", "N/A")
            display_name = dim_name.replace("_", " ").title()

            risk_colors = {
                "critical": "#ef4444", "high": "#f97316",
                "medium": "#f59e0b", "low": "#10b981", "none": "#6b7280"
            }
            risk_color = risk_colors.get(risk, "#6b7280")

            # Progress bar
            bar_color = risk_color
            dim_rows += f"""
            <tr>
                <td style="padding: 12px; border-bottom: 1px solid #e5e7eb;">{display_name}</td>
                <td style="padding: 12px; border-bottom: 1px solid #e5e7eb;">
                    <div style="display: flex; align-items: center; gap: 8px;">
                        <div style="flex: 1; background: #e5e7eb; border-radius: 4px; height: 8px; min-width: 100px;">
                            <div style="background: {bar_color}; height: 8px; border-radius: 4px; width: {score}%;"></div>
                        </div>
                        <span style="font-weight: 600; min-width: 50px;">{score}/100</span>
                    </div>
                </td>
                <td style="padding: 12px; border-bottom: 1px solid #e5e7eb;">
                    <span style="background: {risk_color}; color: white; padding: 2px 8px; border-radius: 12px; font-size: 12px;">{risk}</span>
                </td>
                <td style="padding: 12px; border-bottom: 1px solid #e5e7eb; color: #6b7280; font-size: 14px;">{detail[:60]}</td>
            </tr>"""

        # Build risk items
        risk_items = ""
        risk_assessment = scores.get("risk_assessment", {})
        risk_emojis = {"critical": "🔴", "high": "🟠", "medium": "🟡", "low": "🟢", "info": "ℹ️"}
        for level in ["critical", "high", "medium", "low", "info"]:
            risks = risk_assessment.get(level, [])
            for risk in risks:
                risk_items += f"""
                <div style="background: white; border-radius: 8px; padding: 16px; margin-bottom: 8px; border-left: 4px solid {'#ef4444' if level in ('critical','high') else '#f59e0b' if level == 'medium' else '#10b981'};">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <strong>{risk_emojis.get(level, '')} {risk.get('category', 'Unknown')}</strong>
                        <span style="font-size: 12px; color: #6b7280;">CVSS: {risk.get('cvss_score', 'N/A')}</span>
                    </div>
                    <p style="margin: 8px 0 4px; color: #374151;">{risk.get('description', '')}</p>
                    <p style="margin: 0; font-size: 13px; color: #6b7280;">Impact: {risk.get('impact', '')}</p>
                </div>"""

        # Build recommendations
        rec_items = ""
        recommendations = scores.get("recommendations", [])
        for i, rec in enumerate(recommendations, 1):
            priority = rec.get("priority", "low")
            priority_colors = {"critical": "#ef4444", "high": "#f97316", "medium": "#f59e0b", "low": "#10b981"}
            rec_items += f"""
            <div style="background: white; border-radius: 8px; padding: 16px; margin-bottom: 12px; border-left: 4px solid {priority_colors.get(priority, '#6b7280')};">
                <h4 style="margin: 0 0 8px;">#{i} {rec.get('category', '')}</h4>
                <p style="margin: 0 0 4px;"><strong>Action:</strong> {rec.get('action', '')}</p>
                <p style="margin: 0 0 4px; color: #6b7280;">{rec.get('detail', '')}</p>
                <p style="margin: 0; font-size: 13px;"><strong>Tools:</strong> <code style="background: #f3f4f6; padding: 2px 6px; border-radius: 4px;">{rec.get('tools', '')}</code></p>
            </div>"""

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>FingerprintPilot - Privacy Analysis Report</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; background: #f9fafb; color: #111827; line-height: 1.6; }}
        .container {{ max-width: 900px; margin: 0 auto; padding: 24px; }}
        .header {{ background: linear-gradient(135deg, {primary_color}, {primary_color}dd); color: white; border-radius: 12px; padding: 32px; margin-bottom: 24px; text-align: center; }}
        .header h1 {{ font-size: 28px; margin-bottom: 8px; }}
        .header .timestamp {{ font-size: 14px; opacity: 0.8; }}
        .score-card {{ background: white; border-radius: 12px; padding: 32px; margin-bottom: 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); text-align: center; }}
        .score-circle {{ width: 120px; height: 120px; border-radius: 50%; background: conic-gradient({primary_color} {overall * 3.6}deg, #e5e7eb {overall * 3.6}deg); display: flex; align-items: center; justify-content: center; margin: 0 auto 16px; }}
        .score-inner {{ width: 96px; height: 96px; border-radius: 50%; background: white; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
        .score-number {{ font-size: 32px; font-weight: 700; color: {primary_color}; }}
        .score-grade {{ font-size: 14px; color: #6b7280; }}
        .section {{ background: white; border-radius: 12px; padding: 24px; margin-bottom: 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
        .section h2 {{ font-size: 20px; margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid #e5e7eb; }}
        .section h3 {{ font-size: 16px; margin-bottom: 12px; }}
        table {{ width: 100%; border-collapse: collapse; }}
        th {{ text-align: left; padding: 12px; background: #f9fafb; border-bottom: 2px solid #e5e7eb; font-size: 14px; color: #6b7280; }}
        .summary {{ background: {bg_color}; border-radius: 8px; padding: 16px; margin-bottom: 24px; border-left: 4px solid {primary_color}; }}
        .footer {{ text-align: center; padding: 24px; color: #6b7280; font-size: 14px; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 FingerprintPilot</h1>
            <p>Browser Privacy Analysis Report</p>
            <p class="timestamp">Generated: {self.report_timestamp}</p>
        </div>

        <div class="score-card">
            <div class="score-circle">
                <div class="score-inner">
                    <div class="score-number">{overall}</div>
                    <div class="score-grade">Grade: {grade}</div>
                </div>
            </div>
            <div class="summary">
                {scores.get('summary', '').replace(chr(10), '<br>')}
            </div>
        </div>

        <div class="section">
            <h2>📋 Dimension Analysis</h2>
            <table>
                <thead>
                    <tr>
                        <th>Dimension</th>
                        <th>Score</th>
                        <th>Risk</th>
                        <th>Detail</th>
                    </tr>
                </thead>
                <tbody>
                    {dim_rows}
                </tbody>
            </table>
        </div>

        <div class="section">
            <h2>⚠️ Risk Assessment</h2>
            {risk_items if risk_items else '<p style="color: #6b7280;">No significant risks detected.</p>'}
        </div>

        <div class="section">
            <h2>💡 Recommendations</h2>
            {rec_items}
        </div>

        <div class="footer">
            <p>Generated by <strong>FingerprintPilot</strong> v1.0.0</p>
            <p>Lightweight Browser Fingerprint Analysis & Privacy Detection Engine</p>
        </div>
    </div>
</body>
</html>"""

        return html

    def _generate_text(self) -> str:
        """Generate plain text format report."""
        lines = []
        scores = self.privacy_scores

        lines.append("=" * 60)
        lines.append("  FingerprintPilot - Browser Privacy Analysis Report")
        lines.append("=" * 60)
        lines.append(f"  Generated: {self.report_timestamp}")
        lines.append(f"  Version: 1.0.0")
        lines.append("")

        # Overall Score
        overall = scores.get("overall_score", 0)
        grade = scores.get("overall_grade", "N/A")
        lines.append("-" * 60)
        lines.append("  OVERALL PRIVACY SCORE")
        lines.append("-" * 60)
        lines.append(f"  Grade: {grade}")
        lines.append(f"  Score: {overall}/100")

        filled = overall // 5
        bar = "█" * filled + "░" * (20 - filled)
        lines.append(f"  [{bar}]")
        lines.append("")

        summary = scores.get("summary", "")
        if summary:
            for line in summary.split("\n"):
                lines.append(f"  {line}")
        lines.append("")

        # Dimension Scores
        lines.append("-" * 60)
        lines.append("  DIMENSION ANALYSIS")
        lines.append("-" * 60)

        dim_scores = scores.get("dimension_scores", {})
        for dim_name, dim_data in dim_scores.items():
            score = dim_data.get("score", 0)
            risk = dim_data.get("risk_level", "unknown")
            detail = dim_data.get("detail", "N/A")
            display_name = dim_name.replace("_", " ").title()

            filled_d = score // 5
            bar_d = "█" * filled_d + "░" * (20 - filled_d)
            lines.append(f"  {display_name}:")
            lines.append(f"    Score: {score}/100 [{bar_d}]")
            lines.append(f"    Risk:  {risk}")
            lines.append(f"    Info:  {detail[:70]}")
            lines.append("")

        # Risk Assessment
        lines.append("-" * 60)
        lines.append("  RISK ASSESSMENT")
        lines.append("-" * 60)

        risk_assessment = scores.get("risk_assessment", {})
        has_risks = False
        for level in ["critical", "high", "medium", "low", "info"]:
            risks = risk_assessment.get(level, [])
            if risks:
                has_risks = True
                lines.append(f"  [{level.upper()}]")
                for risk in risks:
                    lines.append(f"    * {risk.get('category', 'Unknown')} (CVSS: {risk.get('cvss_score', 'N/A')})")
                    lines.append(f"      {risk.get('description', '')}")
                    lines.append(f"      Impact: {risk.get('impact', '')}")
                    lines.append("")

        if not has_risks:
            lines.append("  No significant risks detected.")
            lines.append("")

        # Recommendations
        lines.append("-" * 60)
        lines.append("  RECOMMENDATIONS")
        lines.append("-" * 60)

        recommendations = scores.get("recommendations", [])
        for i, rec in enumerate(recommendations, 1):
            lines.append(f"  {i}. [{rec.get('priority', 'low').upper()}] {rec.get('category', 'Unknown')}")
            lines.append(f"     Action: {rec.get('action', '')}")
            lines.append(f"     Detail: {rec.get('detail', '')}")
            lines.append(f"     Tools:  {rec.get('tools', '')}")
            lines.append("")

        lines.append("=" * 60)
        lines.append("  Generated by FingerprintPilot v1.0.0")
        lines.append("  https://github.com/gitstq/FingerprintPilot")
        lines.append("=" * 60)

        return "\n".join(lines)
