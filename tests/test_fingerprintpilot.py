"""Tests for FingerprintPilot - Fingerprint Collector Module"""
import hashlib
import json
import os
import platform
import sys
import unittest
from unittest.mock import patch

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from fingerprintpilot.fingerprint_collector import FingerprintCollector


class TestFingerprintCollector(unittest.TestCase):
    """Test cases for FingerprintCollector."""

    def setUp(self):
        """Set up test fixtures."""
        self.collector = FingerprintCollector()

    def test_initialization(self):
        """Test collector initialization."""
        self.assertIsInstance(self.collector.config, dict)
        self.assertIsInstance(self.collector.collected_data, dict)
        self.assertIsNotNone(self.collector.collection_timestamp)

    def test_collect_all(self):
        """Test full fingerprint collection."""
        data = self.collector.collect_all()
        self.assertIsInstance(data, dict)
        self.assertIn("metadata", data)
        self.assertIn("system_info", data)
        self.assertIn("canvas_fingerprint", data)

        metadata = data["metadata"]
        self.assertEqual(metadata["collector_version"], "1.0.0")
        self.assertGreater(metadata["total_dimensions"], 0)

    def test_collect_system_info(self):
        """Test system info collection."""
        info = self.collector._collect_system_info()
        self.assertIn("platform", info)
        self.assertIn("architecture", info)
        self.assertIn("python_version", info)
        self.assertIn("platform_hash", info)
        self.assertEqual(len(info["platform_hash"]), 16)

    def test_collect_canvas_fingerprint(self):
        """Test canvas fingerprint collection."""
        canvas = self.collector._collect_canvas_fingerprint()
        self.assertIn("canvas_hash", canvas)
        self.assertIn("text_rendering", canvas)
        self.assertIn("shape_rendering", canvas)
        self.assertEqual(len(canvas["canvas_hash"]), 64)  # SHA256
        self.assertEqual(len(canvas["canvas_hash_short"]), 16)

    def test_collect_webgl_info(self):
        """Test WebGL info collection."""
        webgl = self.collector._collect_webgl_info()
        self.assertIn("vendor", webgl)
        self.assertIn("renderer", webgl)
        self.assertIn("webgl_hash", webgl)
        self.assertIn("parameters", webgl)
        self.assertEqual(len(webgl["webgl_hash"]), 16)

    def test_collect_audio_fingerprint(self):
        """Test audio fingerprint collection."""
        audio = self.collector._collect_audio_fingerprint()
        self.assertIn("audio_hash", audio)
        self.assertIn("sample_rate", audio)
        self.assertEqual(audio["sample_rate"], 44100)
        self.assertEqual(len(audio["audio_hash"]), 16)

    def test_collect_screen_properties(self):
        """Test screen properties collection."""
        screen = self.collector._collect_screen_properties()
        self.assertIn("screen_width", screen)
        self.assertIn("screen_height", screen)
        self.assertIn("color_depth", screen)
        self.assertGreater(screen["screen_width"], 0)
        self.assertGreater(screen["screen_height"], 0)

    def test_collect_hardware_info(self):
        """Test hardware info collection."""
        hw = self.collector._collect_hardware_info()
        self.assertIn("cpu_cores", hw)
        self.assertIn("hardware_concurrency", hw)
        self.assertIn("device_memory_gb", hw)
        self.assertGreater(hw["cpu_cores"], 0)

    def test_collect_locale_info(self):
        """Test locale info collection."""
        locale = self.collector._collect_locale_info()
        self.assertIn("languages", locale)
        self.assertIn("timezone", locale)
        self.assertIn("locale_hash", locale)
        self.assertIsInstance(locale["languages"], list)

    def test_collect_network_info(self):
        """Test network info collection."""
        network = self.collector._collect_network_info()
        self.assertIn("connection_type", network)
        self.assertIn("leak_checks", network)
        self.assertIn("network_hash", network)

    def test_collect_storage_api_check(self):
        """Test storage API check."""
        storage = self.collector._collect_storage_api_check()
        self.assertIn("apis", storage)
        self.assertIn("total_apis", storage)
        self.assertGreater(storage["total_apis"], 0)

    def test_collect_font_detection(self):
        """Test font detection."""
        fonts = self.collector._collect_font_detection()
        self.assertIn("detected_fonts", fonts)
        self.assertIn("font_count", fonts)
        self.assertIn("font_hash", fonts)
        self.assertGreater(fonts["font_count"], 0)

    def test_collect_browser_features(self):
        """Test browser features detection."""
        features = self.collector._collect_browser_features()
        self.assertIn("features", features)
        self.assertIn("total_features", features)
        self.assertIn("enabled_features", features)
        self.assertIn("feature_hash", features)

    def test_collect_math_fingerprint(self):
        """Test math fingerprint collection."""
        math_fp = self.collector._collect_math_fingerprint()
        self.assertIn("float_precision", math_fp)
        self.assertIn("math_hash", math_fp)
        self.assertEqual(len(math_fp["math_hash"]), 16)

    def test_collect_timing_fingerprint(self):
        """Test timing fingerprint collection."""
        timing = self.collector._collect_timing_fingerprint()
        self.assertIn("clock_resolution_ns", timing)
        self.assertIn("timing_hash", timing)
        self.assertGreater(timing["clock_resolution_ns"], 0)

    def test_get_fingerprint_hash(self):
        """Test comprehensive fingerprint hash generation."""
        self.collector.collect_all()
        fp_hash = self.collector.get_fingerprint_hash()
        self.assertEqual(len(fp_hash), 64)  # SHA256

    def test_get_entropy_estimate(self):
        """Test entropy estimation."""
        self.collector.collect_all()
        entropy = self.collector.get_entropy_estimate()
        self.assertIsInstance(entropy, dict)
        self.assertIn("canvas_fingerprint", entropy)
        self.assertIn("webgl_info", entropy)

    def test_consistency(self):
        """Test that multiple collections produce consistent results."""
        data1 = FingerprintCollector().collect_all()
        data2 = FingerprintCollector().collect_all()
        # System info should be consistent
        self.assertEqual(data1["system_info"]["platform"], data2["system_info"]["platform"])
        self.assertEqual(data1["system_info"]["architecture"], data2["system_info"]["architecture"])


class TestPrivacyScorer(unittest.TestCase):
    """Test cases for PrivacyScorer."""

    def setUp(self):
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
        from fingerprintpilot.privacy_scorer import PrivacyScorer
        self.collector = FingerprintCollector()
        self.data = self.collector.collect_all()
        self.scorer = PrivacyScorer(self.data)

    def test_calculate_all(self):
        """Test full privacy score calculation."""
        scores = self.scorer.calculate_all()
        self.assertIn("overall_score", scores)
        self.assertIn("overall_grade", scores)
        self.assertIn("dimension_scores", scores)
        self.assertIn("risk_assessment", scores)
        self.assertIn("recommendations", scores)

    def test_overall_score_range(self):
        """Test that overall score is within valid range."""
        scores = self.scorer.calculate_all()
        score = scores["overall_score"]
        self.assertGreaterEqual(score, 0)
        self.assertLessEqual(score, 100)

    def test_dimension_scores(self):
        """Test dimension score calculation."""
        scores = self.scorer.calculate_all()
        dim_scores = scores["dimension_scores"]
        for dim_name, dim_data in dim_scores.items():
            self.assertIn("score", dim_data)
            self.assertIn("max_score", dim_data)
            self.assertIn("risk_level", dim_data)
            self.assertGreaterEqual(dim_data["score"], 0)
            self.assertLessEqual(dim_data["score"], 100)

    def test_risk_assessment(self):
        """Test risk assessment structure."""
        scores = self.scorer.calculate_all()
        risks = scores["risk_assessment"]
        for level in ["critical", "high", "medium", "low", "info"]:
            self.assertIn(level, risks)
            self.assertIsInstance(risks[level], list)

    def test_recommendations(self):
        """Test recommendation generation."""
        scores = self.scorer.calculate_all()
        recs = scores["recommendations"]
        self.assertIsInstance(recs, list)
        for rec in recs:
            self.assertIn("priority", rec)
            self.assertIn("category", rec)
            self.assertIn("action", rec)


class TestReportGenerator(unittest.TestCase):
    """Test cases for ReportGenerator."""

    def setUp(self):
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
        from fingerprintpilot.report_generator import ReportGenerator
        self.collector = FingerprintCollector()
        self.data = self.collector.collect_all()
        from fingerprintpilot.privacy_scorer import PrivacyScorer
        self.scorer = PrivacyScorer(self.data)
        self.scores = self.scorer.calculate_all()
        self.generator = ReportGenerator(self.data, self.scores)

    def test_generate_json(self):
        """Test JSON report generation."""
        report = self.generator.generate("json")
        data = json.loads(report)
        self.assertIn("report_metadata", data)
        self.assertIn("fingerprint_data", data)
        self.assertIn("privacy_analysis", data)

    def test_generate_markdown(self):
        """Test Markdown report generation."""
        report = self.generator.generate("markdown")
        self.assertIn("#", report)
        self.assertIn("FingerprintPilot", report)
        self.assertIn("Privacy", report)

    def test_generate_html(self):
        """Test HTML report generation."""
        report = self.generator.generate("html")
        self.assertIn("<!DOCTYPE html>", report)
        self.assertIn("FingerprintPilot", report)
        self.assertIn("</html>", report)

    def test_generate_text(self):
        """Test text report generation."""
        report = self.generator.generate("text")
        self.assertIn("FingerprintPilot", report)
        self.assertIn("Privacy", report)

    def test_invalid_format(self):
        """Test invalid format handling."""
        with self.assertRaises(ValueError):
            self.generator.generate("xml")


if __name__ == "__main__":
    unittest.main()
