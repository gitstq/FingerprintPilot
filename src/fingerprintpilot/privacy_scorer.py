"""
Privacy Scorer Module - Calculate privacy scores and risk assessments
隐私评分算法模块

Analyzes collected fingerprint data to produce:
- Overall privacy score (0-100)
- Per-dimension risk levels
- Specific vulnerability identification
- Actionable privacy improvement recommendations
"""

import math
import platform
from typing import Any, Dict, List, Optional, Tuple


class PrivacyScorer:
    """Calculate privacy scores and risk assessments from fingerprint data."""

    # Entropy weights for each dimension (higher = more identifying)
    ENTROPY_WEIGHTS = {
        "canvas_fingerprint": 0.15,
        "webgl_info": 0.12,
        "audio_fingerprint": 0.08,
        "font_detection": 0.10,
        "screen_properties": 0.08,
        "hardware_info": 0.07,
        "locale_info": 0.05,
        "browser_features": 0.08,
        "math_fingerprint": 0.03,
        "timing_fingerprint": 0.02,
        "system_info": 0.06,
        "network_info": 0.04,
        "storage_api_check": 0.06,
        "media_device_info": 0.04,
        "battery_info": 0.02,
    }

    # Risk factors that reduce privacy score
    HIGH_RISK_FACTORS = [
        "canvas_fingerprint_available",
        "webgl_unmasked_renderer",
        "audio_context_available",
        "font_detection_count_high",
        "webrtc_enabled",
        "battery_available",
        "gamepad_available",
        "bluetooth_available",
        "usb_available",
    ]

    def __init__(self, fingerprint_data: Dict[str, Any]):
        """Initialize the privacy scorer.

        Args:
            fingerprint_data: Collected fingerprint data from FingerprintCollector.
        """
        self.data = fingerprint_data
        self.scores: Dict[str, Any] = {}
        self.recommendations: List[Dict[str, str]] = []

    def calculate_all(self) -> Dict[str, Any]:
        """Calculate all privacy scores and assessments.

        Returns:
            Comprehensive privacy analysis dictionary.
        """
        dimension_scores = self._calculate_dimension_scores()
        overall_score = self._calculate_overall_score(dimension_scores)
        risk_assessment = self._assess_risks()
        recommendations = self._generate_recommendations(risk_assessment)

        self.scores = {
            "overall_score": overall_score,
            "overall_grade": self._score_to_grade(overall_score),
            "dimension_scores": dimension_scores,
            "risk_assessment": risk_assessment,
            "recommendations": recommendations,
            "summary": self._generate_summary(overall_score, risk_assessment),
        }

        return self.scores

    def _calculate_dimension_scores(self) -> Dict[str, Dict[str, Any]]:
        """Calculate privacy score for each fingerprint dimension."""
        scores = {}

        # Canvas fingerprint score
        canvas = self.data.get("canvas_fingerprint", {})
        if isinstance(canvas, dict) and "error" not in canvas:
            canvas_uniqueness = canvas.get("uniqueness_estimate", "common")
            uniqueness_map = {
                "highly_unique": 20, "moderately_unique": 40,
                "somewhat_unique": 60, "common": 80,
            }
            scores["canvas_fingerprint"] = {
                "score": uniqueness_map.get(canvas_uniqueness, 50),
                "max_score": 100,
                "risk_level": self._score_to_risk(uniqueness_map.get(canvas_uniqueness, 50)),
                "detail": f"Canvas fingerprint uniqueness: {canvas_uniqueness}",
                "hash": canvas.get("canvas_hash_short", "N/A"),
            }
        else:
            scores["canvas_fingerprint"] = {
                "score": 100, "max_score": 100,
                "risk_level": "none",
                "detail": "Canvas fingerprinting blocked or unavailable",
            }

        # WebGL info score
        webgl = self.data.get("webgl_info", {})
        if isinstance(webgl, dict) and "error" not in webgl:
            webgl_score = 60
            renderer = webgl.get("renderer", "")
            if "ANGLE" in renderer or "llvmpipe" in renderer:
                webgl_score = 50  # More generic = slightly better
            if webgl.get("extensions_count", 0) > 40:
                webgl_score -= 10

            scores["webgl_info"] = {
                "score": webgl_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(webgl_score),
                "detail": f"WebGL renderer exposes: {renderer[:60]}",
                "hash": webgl.get("webgl_hash", "N/A"),
            }
        else:
            scores["webgl_info"] = {
                "score": 100, "max_score": 100,
                "risk_level": "none",
                "detail": "WebGL blocked or unavailable",
            }

        # Audio fingerprint score
        audio = self.data.get("audio_fingerprint", {})
        if isinstance(audio, dict) and "error" not in audio:
            audio_score = 65
            scores["audio_fingerprint"] = {
                "score": audio_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(audio_score),
                "detail": "AudioContext fingerprinting is possible",
                "hash": audio.get("audio_hash", "N/A"),
            }
        else:
            scores["audio_fingerprint"] = {
                "score": 100, "max_score": 100,
                "risk_level": "none",
                "detail": "AudioContext blocked or unavailable",
            }

        # Font detection score
        fonts = self.data.get("font_detection", {})
        if isinstance(fonts, dict) and "error" not in fonts:
            font_count = fonts.get("font_count", 0)
            if font_count > 50:
                font_score = 25
            elif font_count > 30:
                font_score = 40
            elif font_count > 15:
                font_score = 55
            else:
                font_score = 70

            scores["font_detection"] = {
                "score": font_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(font_score),
                "detail": f"{font_count} fonts detected, {fonts.get('unique_fonts_detected', 0)} unique",
                "hash": fonts.get("font_hash", "N/A"),
            }
        else:
            scores["font_detection"] = {
                "score": 100, "max_score": 100,
                "risk_level": "none",
                "detail": "Font detection blocked",
            }

        # Screen properties score
        screen = self.data.get("screen_properties", {})
        if isinstance(screen, dict) and "error" not in screen:
            screen_score = 70
            pixel_ratio = screen.get("pixel_ratio", 1.0)
            if pixel_ratio != 1.0:
                screen_score -= 10

            scores["screen_properties"] = {
                "score": screen_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(screen_score),
                "detail": f"Screen: {screen.get('screen_width', '?')}x{screen.get('screen_height', '?')} @ {pixel_ratio}x",
                "hash": screen.get("screen_hash", "N/A"),
            }
        else:
            scores["screen_properties"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "Screen info partially available",
            }

        # Hardware info score
        hw = self.data.get("hardware_info", {})
        if isinstance(hw, dict) and "error" not in hw:
            hw_score = 65
            scores["hardware_info"] = {
                "score": hw_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(hw_score),
                "detail": f"CPU: {hw.get('cpu_cores', '?')} cores, Memory: {hw.get('device_memory_gb', '?')}GB",
                "hash": hw.get("hardware_hash", "N/A"),
            }
        else:
            scores["hardware_info"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "Hardware info partially available",
            }

        # Locale info score
        locale = self.data.get("locale_info", {})
        if isinstance(locale, dict) and "error" not in locale:
            locale_score = 75
            scores["locale_info"] = {
                "score": locale_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(locale_score),
                "detail": f"Language: {locale.get('language', '?')}, TZ: {locale.get('timezone', '?')}",
                "hash": locale.get("locale_hash", "N/A"),
            }
        else:
            scores["locale_info"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "Locale info partially available",
            }

        # Network info score
        network = self.data.get("network_info", {})
        if isinstance(network, dict) and "error" not in network:
            net_score = 60
            leak_checks = network.get("leak_checks", {})
            webrtc_enabled = leak_checks.get("webrtc_enabled", True)
            if webrtc_enabled:
                net_score -= 15

            scores["network_info"] = {
                "score": net_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(net_score),
                "detail": f"WebRTC {'enabled (IP leak risk)' if webrtc_enabled else 'disabled'}",
                "hash": network.get("network_hash", "N/A"),
            }
        else:
            scores["network_info"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "Network info partially available",
            }

        # Storage API score
        storage = self.data.get("storage_api_check", {})
        if isinstance(storage, dict) and "error" not in storage:
            high_risk = storage.get("high_risk_apis", 0)
            storage_score = max(20, 100 - high_risk * 15)

            scores["storage_api_check"] = {
                "score": storage_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(storage_score),
                "detail": f"{high_risk} high-risk APIs available",
            }
        else:
            scores["storage_api_check"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "Storage API check partially available",
            }

        # Browser features score
        features = self.data.get("browser_features", {})
        if isinstance(features, dict) and "error" not in features:
            enabled = features.get("enabled_features", 0)
            total = features.get("total_features", 1)
            coverage = enabled / total if total > 0 else 0
            feature_score = max(20, int(100 - coverage * 60))

            scores["browser_features"] = {
                "score": feature_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(feature_score),
                "detail": f"{enabled}/{total} features enabled ({features.get('feature_coverage', 0)}%)",
                "hash": features.get("feature_hash", "N/A"),
            }
        else:
            scores["browser_features"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "Feature detection partially available",
            }

        # Math fingerprint score (usually low risk)
        math_fp = self.data.get("math_fingerprint", {})
        if isinstance(math_fp, dict) and "error" not in math_fp:
            scores["math_fingerprint"] = {
                "score": 85,
                "max_score": 100,
                "risk_level": "low",
                "detail": "Math precision fingerprinting has limited uniqueness",
                "hash": math_fp.get("math_hash", "N/A"),
            }
        else:
            scores["math_fingerprint"] = {
                "score": 90, "max_score": 100,
                "risk_level": "none",
                "detail": "Math fingerprinting not available",
            }

        # Timing fingerprint score (usually low risk)
        timing = self.data.get("timing_fingerprint", {})
        if isinstance(timing, dict) and "error" not in timing:
            scores["timing_fingerprint"] = {
                "score": 88,
                "max_score": 100,
                "risk_level": "low",
                "detail": f"Clock resolution: {timing.get('clock_resolution_ns', '?')}ns",
                "hash": timing.get("timing_hash", "N/A"),
            }
        else:
            scores["timing_fingerprint"] = {
                "score": 90, "max_score": 100,
                "risk_level": "none",
                "detail": "Timing fingerprinting not available",
            }

        # Media device score
        media = self.data.get("media_device_info", {})
        if isinstance(media, dict) and "error" not in media:
            media_score = 70
            if media.get("has_camera"):
                media_score -= 10
            if media.get("has_microphone"):
                media_score -= 10

            scores["media_device_info"] = {
                "score": media_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(media_score),
                "detail": f"{media.get('total_devices', 0)} media devices detected",
                "hash": media.get("media_device_hash", "N/A"),
            }
        else:
            scores["media_device_info"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "Media device info not available",
            }

        # Battery score
        battery = self.data.get("battery_info", {})
        if isinstance(battery, dict) and "error" not in battery:
            bat_score = 90 if not battery.get("battery_available") else 60
            scores["battery_info"] = {
                "score": bat_score,
                "max_score": 100,
                "risk_level": self._score_to_risk(bat_score),
                "detail": battery.get("note", f"Battery: {battery.get('level', '?')}%"),
            }
        else:
            scores["battery_info"] = {
                "score": 90, "max_score": 100,
                "risk_level": "none",
                "detail": "Battery API not available",
            }

        # System info score
        sys_info = self.data.get("system_info", {})
        if isinstance(sys_info, dict) and "error" not in sys_info:
            scores["system_info"] = {
                "score": 60,
                "max_score": 100,
                "risk_level": "medium",
                "detail": f"Platform: {sys_info.get('platform', '?')} {sys_info.get('architecture', '?')}",
                "hash": sys_info.get("platform_hash", "N/A"),
            }
        else:
            scores["system_info"] = {
                "score": 80, "max_score": 100,
                "risk_level": "low",
                "detail": "System info partially available",
            }

        return scores

    def _calculate_overall_score(self, dimension_scores: Dict[str, Dict[str, Any]]) -> int:
        """Calculate weighted overall privacy score."""
        total_weight = 0
        weighted_sum = 0

        for dim_name, dim_data in dimension_scores.items():
            weight = self.ENTROPY_WEIGHTS.get(dim_name, 0.05)
            score = dim_data.get("score", 50)
            weighted_sum += score * weight
            total_weight += weight

        if total_weight > 0:
            overall = weighted_sum / total_weight
        else:
            overall = 50

        return max(0, min(100, round(overall)))

    def _assess_risks(self) -> Dict[str, Any]:
        """Assess specific privacy risks."""
        risks = {
            "critical": [],
            "high": [],
            "medium": [],
            "low": [],
            "info": [],
        }

        # Check Canvas fingerprinting
        canvas = self.data.get("canvas_fingerprint", {})
        if isinstance(canvas, dict) and "error" not in canvas:
            uniqueness = canvas.get("uniqueness_estimate", "")
            if uniqueness in ("highly_unique", "moderately_unique"):
                risks["high"].append({
                    "category": "Canvas Fingerprinting",
                    "description": "Your browser canvas produces a highly unique fingerprint",
                    "impact": "Websites can identify and track you across visits",
                    "cvss_score": 6.5,
                })

        # Check WebGL
        webgl = self.data.get("webgl_info", {})
        if isinstance(webgl, dict) and "error" not in webgl:
            renderer = webgl.get("renderer", "")
            if renderer:
                risks["medium"].append({
                    "category": "WebGL Fingerprinting",
                    "description": f"GPU renderer info exposed: {renderer[:50]}",
                    "impact": "Adds to browser uniqueness, helps build tracking profile",
                    "cvss_score": 5.0,
                })

        # Check WebRTC
        network = self.data.get("network_info", {})
        if isinstance(network, dict):
            leak_checks = network.get("leak_checks", {})
            if leak_checks.get("webrtc_enabled"):
                risks["high"].append({
                    "category": "WebRTC IP Leak",
                    "description": "WebRTC is enabled, potentially exposing real IP address",
                    "impact": "Can bypass VPN/proxy and reveal your actual location",
                    "cvss_score": 7.5,
                })

        # Check fonts
        fonts = self.data.get("font_detection", {})
        if isinstance(fonts, dict) and "error" not in fonts:
            font_count = fonts.get("font_count", 0)
            if font_count > 30:
                risks["medium"].append({
                    "category": "Font Fingerprinting",
                    "description": f"{font_count} fonts detected, creating a distinctive profile",
                    "impact": "Font combination significantly contributes to uniqueness",
                    "cvss_score": 4.5,
                })

        # Check storage APIs
        storage = self.data.get("storage_api_check", {})
        if isinstance(storage, dict):
            high_risk = storage.get("high_risk_apis", 0)
            if high_risk > 3:
                risks["medium"].append({
                    "category": "Storage API Exposure",
                    "description": f"{high_risk} high-risk storage APIs available",
                    "impact": "Websites can store persistent tracking data",
                    "cvss_score": 5.5,
                })

        # Check browser features
        features = self.data.get("browser_features", {})
        if isinstance(features, dict):
            feats = features.get("features", {})
            if feats.get("gamepad"):
                risks["low"].append({
                    "category": "Gamepad API",
                    "description": "Gamepad API is available",
                    "impact": "Minor: can detect connected gaming devices",
                    "cvss_score": 2.0,
                })

        # Check media devices
        media = self.data.get("media_device_info", {})
        if isinstance(media, dict) and media.get("has_camera"):
            risks["low"].append({
                "category": "Media Device Enumeration",
                "description": "Camera device detected",
                "impact": "Device presence can be used as fingerprint component",
                "cvss_score": 2.5,
            })

        # General info
        risks["info"].append({
            "category": "System Information",
            "description": f"Platform: {platform.system()}, Arch: {platform.machine()}",
            "impact": "Basic system info is always exposed to websites",
            "cvss_score": 1.0,
        })

        return risks

    def _generate_recommendations(self, risk_assessment: Dict[str, Any]) -> List[Dict[str, str]]:
        """Generate actionable privacy improvement recommendations."""
        recommendations = []

        # Canvas
        if any(r["category"] == "Canvas Fingerprinting" for r in risk_assessment.get("high", [])):
            recommendations.append({
                "priority": "high",
                "category": "Canvas Fingerprinting",
                "action": "Use a privacy-focused browser or install canvas randomization extension",
                "detail": "Consider using Firefox with resistFingerprinting or Tor Browser",
                "tools": "Tor Browser, Firefox (privacy.resistFingerprinting), Canvas Blocker extension",
            })

        # WebRTC
        if any(r["category"] == "WebRTC IP Leak" for r in risk_assessment.get("high", [])):
            recommendations.append({
                "priority": "critical",
                "category": "WebRTC IP Leak",
                "action": "Disable WebRTC in browser settings or use a WebRTC blocking extension",
                "detail": "WebRTC can leak your real IP even behind VPN/proxy",
                "tools": "uBlock Origin, Privacy Badger, browser about:config settings",
            })

        # WebGL
        if any(r["category"] == "WebGL Fingerprinting" for r in risk_assessment.get("medium", [])):
            recommendations.append({
                "priority": "medium",
                "category": "WebGL Fingerprinting",
                "action": "Disable WebGL or use a browser that randomizes WebGL data",
                "detail": "WebGL exposes GPU hardware details that contribute to fingerprinting",
                "tools": "Firefox (webgl.disabled=true), Canvas Blocker extension",
            })

        # Fonts
        if any(r["category"] == "Font Fingerprinting" for r in risk_assessment.get("medium", [])):
            recommendations.append({
                "priority": "medium",
                "category": "Font Fingerprinting",
                "action": "Limit installed fonts or use font randomization",
                "detail": "Fewer fonts = less unique fingerprint",
                "tools": "Font fingerprint randomization in privacy browsers",
            })

        # Storage
        if any(r["category"] == "Storage API Exposure" for r in risk_assessment.get("medium", [])):
            recommendations.append({
                "priority": "medium",
                "category": "Storage API Exposure",
                "action": "Configure browser to clear cookies and site data on exit",
                "detail": "Regular clearing of storage reduces long-term tracking",
                "tools": "Browser privacy settings, Cookie AutoDelete extension",
            })

        # General recommendations
        recommendations.append({
            "priority": "low",
            "category": "General Privacy",
            "action": "Use a privacy-focused browser as your daily driver",
            "detail": "Browsers like Firefox with hardened privacy settings or Brave offer better protection",
            "tools": "Firefox, Brave, Tor Browser, LibreWolf",
        })

        recommendations.append({
            "priority": "low",
            "category": "VPN Usage",
            "action": "Consider using a reputable VPN service",
            "detail": "A VPN hides your real IP and encrypts your traffic",
            "tools": "Mullvad VPN, ProtonVPN, IVPN",
        })

        # Sort by priority
        priority_order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        recommendations.sort(key=lambda r: priority_order.get(r["priority"], 4))

        return recommendations

    def _generate_summary(self, overall_score: int, risk_assessment: Dict[str, Any]) -> str:
        """Generate a human-readable privacy summary."""
        grade = self._score_to_grade(overall_score)

        total_risks = sum(len(v) for v in risk_assessment.values())
        critical_count = len(risk_assessment.get("critical", []))
        high_count = len(risk_assessment.get("high", []))
        medium_count = len(risk_assessment.get("medium", []))

        if overall_score >= 80:
            status = "Your browser fingerprint is relatively private."
        elif overall_score >= 60:
            status = "Your browser fingerprint has moderate privacy risks."
        elif overall_score >= 40:
            status = "Your browser fingerprint exposes significant tracking vectors."
        else:
            status = "Your browser fingerprint is highly unique and trackable."

        summary = (
            f"Privacy Grade: {grade} ({overall_score}/100)\n"
            f"{status}\n"
            f"Total risks identified: {total_risks} "
            f"({critical_count} critical, {high_count} high, {medium_count} medium)"
        )

        return summary

    @staticmethod
    def _score_to_grade(score: int) -> str:
        """Convert numeric score to letter grade."""
        if score >= 90:
            return "A+"
        elif score >= 80:
            return "A"
        elif score >= 70:
            return "B"
        elif score >= 60:
            return "C"
        elif score >= 50:
            return "D"
        elif score >= 40:
            return "E"
        else:
            return "F"

    @staticmethod
    def _score_to_risk(score: int) -> str:
        """Convert privacy score to risk level."""
        if score >= 80:
            return "low"
        elif score >= 60:
            return "medium"
        elif score >= 40:
            return "high"
        else:
            return "critical"
