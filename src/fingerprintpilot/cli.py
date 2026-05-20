"""
FingerprintPilot CLI - Command Line Interface
命令行入口

Usage:
    fingerprintpilot scan              Run full fingerprint analysis
    fingerprintpilot scan --format json Output in JSON format
    fingerprintpilot scan --output report.html  Save report to file
    fingerprintpilot score              Show privacy score only
    fingerprintpilot risks              Show risk assessment only
    fingerprintpilot dims               Show dimension scores
    fingerprintpilot hash               Show fingerprint hash
    fingerprintpilot version            Show version info
"""

import argparse
import json
import os
import sys
import time
from typing import Optional


def create_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(
        prog="fingerprintpilot",
        description="🔍 FingerprintPilot - Lightweight Browser Fingerprint Analysis & Privacy Detection Engine",
        epilog="Example: fingerprintpilot scan --format html --output report.html",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version="FingerprintPilot v1.0.0"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Scan command
    scan_parser = subparsers.add_parser(
        "scan",
        help="Run full fingerprint analysis and generate report",
        description="Collect fingerprint data, calculate privacy scores, and generate a comprehensive report."
    )
    scan_parser.add_argument(
        "-f", "--format",
        choices=["json", "markdown", "html", "text"],
        default="tui",
        help="Output format (default: TUI dashboard)"
    )
    scan_parser.add_argument(
        "-o", "--output",
        type=str,
        default=None,
        help="Save report to file (e.g., report.html, report.json)"
    )
    scan_parser.add_argument(
        "--no-animation",
        action="store_true",
        help="Disable scanning animation"
    )
    scan_parser.add_argument(
        "--compact",
        action="store_true",
        help="Show compact output"
    )

    # Score command
    score_parser = subparsers.add_parser(
        "score",
        help="Show privacy score only",
        description="Calculate and display the overall privacy score."
    )
    score_parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON"
    )

    # Risks command
    risks_parser = subparsers.add_parser(
        "risks",
        help="Show risk assessment",
        description="Display detailed privacy risk assessment."
    )

    # Dims command
    dims_parser = subparsers.add_parser(
        "dims",
        help="Show dimension scores",
        description="Display privacy scores for each fingerprint dimension."
    )

    # Hash command
    hash_parser = subparsers.add_parser(
        "hash",
        help="Show fingerprint hash",
        description="Generate and display the comprehensive fingerprint hash."
    )

    # Compare command
    compare_parser = subparsers.add_parser(
        "compare",
        help="Compare two fingerprint reports",
        description="Compare two JSON fingerprint reports and show differences."
    )
    compare_parser.add_argument(
        "file1",
        type=str,
        help="Path to first report JSON file"
    )
    compare_parser.add_argument(
        "file2",
        type=str,
        help="Path to second report JSON file"
    )

    return parser


def run_scan(args: argparse.Namespace) -> int:
    """Execute the scan command."""
    from .fingerprint_collector import FingerprintCollector
    from .privacy_scorer import PrivacyScorer
    from .report_generator import ReportGenerator
    from .tui_dashboard import TUIDashboard

    # Collect fingerprint data
    collector = FingerprintCollector()

    if not args.no_animation:
        dashboard_placeholder = TUIDashboard({})
        dashboard_placeholder.animate_scan()

    print("\n  🔍 Collecting fingerprint data...")
    fingerprint_data = collector.collect_all()

    # Calculate privacy scores
    print("  📊 Calculating privacy scores...")
    scorer = PrivacyScorer(fingerprint_data)
    privacy_scores = scorer.calculate_all()

    # Determine output format
    fmt = args.format
    if args.compact:
        fmt = "compact"

    if fmt == "tui":
        # Show TUI dashboard
        dashboard = TUIDashboard(privacy_scores, fingerprint_data)
        print("\n" + dashboard.render("dashboard"))

        if args.output:
            # Also save a markdown report
            generator = ReportGenerator(fingerprint_data, privacy_scores)
            report = generator.generate("markdown", args.output)
            print(f"\n  💾 Report saved to: {args.output}")
    elif fmt == "compact":
        dashboard = TUIDashboard(privacy_scores, fingerprint_data)
        print(dashboard.render("compact"))
    else:
        # Generate report in specified format
        generator = ReportGenerator(fingerprint_data, privacy_scores)
        report = generator.generate(fmt, args.output)

        if args.output:
            print(f"  💾 Report saved to: {args.output}")
        else:
            print(report)

    return 0


def run_score(args: argparse.Namespace) -> int:
    """Execute the score command."""
    from .fingerprint_collector import FingerprintCollector
    from .privacy_scorer import PrivacyScorer
    from .tui_dashboard import TUIDashboard

    collector = FingerprintCollector()
    fingerprint_data = collector.collect_all()
    scorer = PrivacyScorer(fingerprint_data)
    privacy_scores = scorer.calculate_all()

    if args.json:
        result = {
            "score": privacy_scores["overall_score"],
            "grade": privacy_scores["overall_grade"],
            "summary": privacy_scores["summary"],
        }
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        dashboard = TUIDashboard(privacy_scores)
        overall = privacy_scores["overall_score"]
        grade = privacy_scores["overall_grade"]
        score_color = "green" if overall >= 80 else "yellow" if overall >= 60 else "red"
        print(f"\n  {dashboard._e('shield')} Privacy Score: {dashboard._c(str(overall), score_color)}/100 ({dashboard._c(grade, score_color)})")
        print(f"  {dashboard._render_score_bar(overall)}")
        print(f"\n  {privacy_scores['summary']}")

    return 0


def run_risks(args: argparse.Namespace) -> int:
    """Execute the risks command."""
    from .fingerprint_collector import FingerprintCollector
    from .privacy_scorer import PrivacyScorer
    from .tui_dashboard import TUIDashboard

    collector = FingerprintCollector()
    fingerprint_data = collector.collect_all()
    scorer = PrivacyScorer(fingerprint_data)
    privacy_scores = scorer.calculate_all()

    dashboard = TUIDashboard(privacy_scores, fingerprint_data)
    print(dashboard.render("risks_only"))

    return 0


def run_dims(args: argparse.Namespace) -> int:
    """Execute the dims command."""
    from .fingerprint_collector import FingerprintCollector
    from .privacy_scorer import PrivacyScorer
    from .tui_dashboard import TUIDashboard

    collector = FingerprintCollector()
    fingerprint_data = collector.collect_all()
    scorer = PrivacyScorer(fingerprint_data)
    privacy_scores = scorer.calculate_all()

    dashboard = TUIDashboard(privacy_scores, fingerprint_data)
    scores = privacy_scores.get("dimension_scores", {})

    print(f"\n  {dashboard._e('chart')} Dimension Privacy Scores")
    print("")

    for dim_name, dim_data in scores.items():
        score = dim_data.get("score", 0)
        risk = dim_data.get("risk_level", "unknown")
        display_name = dim_name.replace("_", " ").title()
        bar = dashboard._render_score_bar(score, width=20)
        risk_indicators = {
            "critical": dashboard._c("●", "red"),
            "high": dashboard._c("●", "yellow"),
            "medium": dashboard._c("●", "yellow"),
            "low": dashboard._c("●", "green"),
            "none": dashboard._c("●", "gray"),
        }
        risk_ind = risk_indicators.get(risk, dashboard._c("●", "gray"))
        print(f"  {risk_ind} {display_name.ljust(22)} {dashboard._c(f'{score:3d}/100', 'bold')} {bar}")

    print("")

    return 0


def run_hash(args: argparse.Namespace) -> int:
    """Execute the hash command."""
    from .fingerprint_collector import FingerprintCollector

    collector = FingerprintCollector()
    fingerprint_data = collector.collect_all()
    fp_hash = collector.get_fingerprint_hash()

    print(f"\n  🔑 Comprehensive Fingerprint Hash:")
    print(f"  {fp_hash}")
    print(f"  {fp_hash[:32]}...")
    print(f"")

    # Show per-dimension hashes
    print("  Per-dimension hashes:")
    for key, value in fingerprint_data.items():
        if isinstance(value, dict):
            for suffix in ("_hash", "_hash_short"):
                h = value.get(suffix)
                if h:
                    display_name = key.replace("_", " ").title()
                    print(f"    {display_name.ljust(25)}: {h}")

    print("")

    return 0


def run_compare(args: argparse.Namespace) -> int:
    """Execute the compare command."""
    try:
        with open(args.file1, "r", encoding="utf-8") as f:
            report1 = json.load(f)
        with open(args.file2, "r", encoding="utf-8") as f:
            report2 = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"  ❌ Error loading report files: {e}", file=sys.stderr)
        return 1

    # Extract scores
    score1 = report1.get("privacy_analysis", {}).get("overall_score", "N/A")
    score2 = report2.get("privacy_analysis", {}).get("overall_score", "N/A")
    grade1 = report1.get("privacy_analysis", {}).get("overall_grade", "N/A")
    grade2 = report2.get("privacy_analysis", {}).get("overall_grade", "N/A")

    print(f"\n  📊 Fingerprint Comparison Report")
    print(f"  {'─' * 50}")
    print(f"  Report 1: {args.file1}")
    print(f"    Score: {score1}/100 (Grade: {grade1})")
    print(f"  Report 2: {args.file2}")
    print(f"    Score: {score2}/100 (Grade: {grade2})")
    print(f"  {'─' * 50}")

    # Compare dimension scores
    dims1 = report1.get("privacy_analysis", {}).get("dimension_scores", {})
    dims2 = report2.get("privacy_analysis", {}).get("dimension_scores", {})

    print(f"\n  Dimension Score Differences:")
    print(f"  {'Dimension':<25} {'Report 1':>10} {'Report 2':>10} {'Delta':>10}")
    print(f"  {'─' * 60}")

    all_dims = set(list(dims1.keys()) + list(dims2.keys()))
    for dim in sorted(all_dims):
        s1 = dims1.get(dim, {}).get("score", 0)
        s2 = dims2.get(dim, {}).get("score", 0)
        delta = s2 - s1
        delta_str = f"+{delta}" if delta > 0 else str(delta)
        display_name = dim.replace("_", " ").title()
        print(f"  {display_name:<25} {s1:>10} {s2:>10} {delta_str:>10}")

    print("")

    return 0


def main(argv: Optional[list] = None) -> int:
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args(argv)

    if not args.command:
        parser.print_help()
        return 0

    commands = {
        "scan": run_scan,
        "score": run_score,
        "risks": run_risks,
        "dims": run_dims,
        "hash": run_hash,
        "compare": run_compare,
    }

    handler = commands.get(args.command)
    if not handler:
        parser.print_help()
        return 1

    try:
        return handler(args)
    except KeyboardInterrupt:
        print("\n  👋 Interrupted by user.")
        return 130
    except Exception as e:
        print(f"\n  ❌ Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
