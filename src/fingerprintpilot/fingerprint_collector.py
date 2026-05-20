"""
Fingerprint Collector Module - Browser fingerprint data collection engine
浏览器指纹数据采集引擎

Collects fingerprint data across multiple dimensions:
- Canvas fingerprint
- WebGL renderer info
- Audio context fingerprint
- Screen & display properties
- Hardware concurrency
- Language & timezone
- Platform & user agent
- Font detection
- Storage & API availability
- Network information
"""

import hashlib
import json
import math
import os
import platform
import struct
import sys
import time
import urllib.parse
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


class FingerprintCollector:
    """Core fingerprint data collector across multiple browser dimensions."""

    # Known browser fonts for detection simulation
    COMMON_FONTS = [
        "Arial", "Arial Black", "Comic Sans MS", "Courier New", "Georgia",
        "Impact", "Lucida Console", "Lucida Sans Unicode", "Microsoft Sans Serif",
        "Palatino Linotype", "Tahoma", "Times New Roman", "Trebuchet MS", "Verdana",
        "Wingdings", "Helvetica", "Helvetica Neue", "Monaco", "Menlo",
        "SF Pro Display", "SF Pro Text", "Apple Color Emoji", "Segoe UI",
        "Cantarell", "Fira Sans", "Fira Code", "Source Code Pro", "Ubuntu",
        "Noto Sans", "Noto Sans CJK SC", "PingFang SC", "Microsoft YaHei",
        "SimSun", "SimHei", "KaiTi", "FangSong",
    ]

    # Risky storage APIs to check
    STORAGE_APIS = [
        "localStorage", "sessionStorage", "indexedDB", "WebSQL",
        "cookies", "serviceWorkers", "cacheAPI", "fileSystemAPI",
        "webRTC", "gamepadAPI", "speechSynthesis", "bluetoothAPI",
        "usbAPI", "serialAPI", "hidAPI", "nfcAPI",
    ]

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """Initialize the fingerprint collector.

        Args:
            config: Optional configuration dictionary for customizing collection.
        """
        self.config = config or {}
        self.collected_data: Dict[str, Any] = {}
        self.collection_timestamp = datetime.now(timezone.utc).isoformat()
        self._entropy_scores: Dict[str, float] = {}

    def collect_all(self) -> Dict[str, Any]:
        """Collect all available fingerprint dimensions.

        Returns:
            Dictionary containing all collected fingerprint data.
        """
        collectors = [
            ("system_info", self._collect_system_info),
            ("canvas_fingerprint", self._collect_canvas_fingerprint),
            ("webgl_info", self._collect_webgl_info),
            ("audio_fingerprint", self._collect_audio_fingerprint),
            ("screen_properties", self._collect_screen_properties),
            ("hardware_info", self._collect_hardware_info),
            ("locale_info", self._collect_locale_info),
            ("network_info", self._collect_network_info),
            ("storage_api_check", self._collect_storage_api_check),
            ("font_detection", self._collect_font_detection),
            ("browser_features", self._collect_browser_features),
            ("math_fingerprint", self._collect_math_fingerprint),
            ("timing_fingerprint", self._collect_timing_fingerprint),
            ("media_device_info", self._collect_media_device_info),
            ("battery_info", self._collect_battery_info),
        ]

        for name, collector in collectors:
            try:
                self.collected_data[name] = collector()
            except Exception as e:
                self.collected_data[name] = {
                    "error": str(e),
                    "status": "collection_failed"
                }

        self.collected_data["metadata"] = {
            "collection_timestamp": self.collection_timestamp,
            "collector_version": "1.0.0",
            "total_dimensions": len(collectors),
            "successful_collections": sum(
                1 for v in self.collected_data.values()
                if not isinstance(v, dict) or v.get("status") != "collection_failed"
            ),
        }

        return self.collected_data

    def _collect_system_info(self) -> Dict[str, Any]:
        """Collect system and platform information."""
        info = {
            "platform": platform.system(),
            "platform_release": platform.release(),
            "platform_version": platform.version(),
            "architecture": platform.machine(),
            "processor": platform.processor(),
            "hostname": platform.node(),
            "python_version": platform.python_version(),
            "os_name": os.name,
        }

        # Simulate browser user agent parsing
        ua_parts = []
        if info["platform"] == "Darwin":
            ua_parts.append(f"Mozilla/5.0 (Macintosh; Intel Mac OS X {info['platform_release'].replace('.', '_')})")
        elif info["platform"] == "Linux":
            ua_parts.append(f"Mozilla/5.0 (X11; Linux x86_64)")
        elif info["platform"] == "Windows":
            ua_parts.append(f"Mozilla/5.0 (Windows NT {info['platform_release']}.0)")
        else:
            ua_parts.append(f"Mozilla/5.0 ({info['platform']})")

        ua_parts.append(f"Python/{info['python_version']}")
        info["simulated_user_agent"] = " ".join(ua_parts)

        # Generate platform hash for fingerprinting
        platform_str = f"{info['platform']}|{info['architecture']}|{info['processor']}"
        info["platform_hash"] = hashlib.sha256(platform_str.encode()).hexdigest()[:16]

        return info

    def _collect_canvas_fingerprint(self) -> Dict[str, Any]:
        """Simulate canvas fingerprint collection.

        In a browser context, this would render text and shapes to a canvas
        element and extract the pixel data hash. Here we simulate the process.
        """
        # Simulate canvas rendering by generating deterministic visual data
        canvas_data = []

        # Text rendering simulation
        test_strings = [
            "FingerprintPilot 🖥️",
            "Hello, World! 你好世界",
            "Cwm fjord veg balks nth pyx quiz",
            "0123456789 ABCDEFabcdef",
        ]

        for text in test_strings:
            # Simulate font metrics that vary across systems
            text_bytes = text.encode("utf-8")
            text_hash = hashlib.md5(text_bytes).hexdigest()

            # Simulate glyph width variations based on platform
            base_width = len(text) * 8.5
            platform_modifier = {
                "Darwin": 1.02, "Linux": 0.98, "Windows": 1.0
            }.get(platform.system(), 1.0)

            canvas_data.append({
                "text": text[:20] + ("..." if len(text) > 20 else ""),
                "text_hash": text_hash,
                "simulated_width": round(base_width * platform_modifier, 2),
                "simulated_height": 16.0,
            })

        # Shape rendering simulation
        shapes = []
        for i in range(5):
            size = 50 + i * 20
            shape_hash = hashlib.sha256(
                f"shape_{size}_{platform.system()}".encode()
            ).hexdigest()[:12]
            shapes.append({
                "type": ["rect", "circle", "triangle", "arc", "bezier"][i],
                "size": size,
                "render_hash": shape_hash,
            })

        # Generate overall canvas fingerprint hash
        all_data = json.dumps(canvas_data + shapes, sort_keys=True)
        canvas_hash = hashlib.sha256(all_data.encode()).hexdigest()

        return {
            "text_rendering": canvas_data,
            "shape_rendering": shapes,
            "canvas_hash": canvas_hash,
            "canvas_hash_short": canvas_hash[:16],
            "uniqueness_estimate": self._estimate_uniqueness(canvas_hash),
        }

    def _collect_webgl_info(self) -> Dict[str, Any]:
        """Simulate WebGL renderer and capability detection."""
        system = platform.system()

        # Simulate common GPU/render configurations
        gpu_profiles = {
            "Darwin": {
                "vendor": "Apple Inc.",
                "renderer": "Apple GPU",
                "version": "WebGL 2.0",
                "max_texture_size": 16384,
                "max_renderbuffer_size": 16384,
                "extensions_count": 38,
            },
            "Linux": {
                "vendor": "Mesa",
                "renderer": "llvmpipe (LLVM 15.0.7, 256 bits)",
                "version": "WebGL 2.0",
                "max_texture_size": 8192,
                "max_renderbuffer_size": 8192,
                "extensions_count": 42,
            },
            "Windows": {
                "vendor": "Google Inc. (NVIDIA)",
                "renderer": "ANGLE (NVIDIA, NVIDIA GeForce GTX 1060 Direct3D11 vs_5_0 ps_5_0)",
                "version": "WebGL 2.0",
                "max_texture_size": 16384,
                "max_renderbuffer_size": 16384,
                "extensions_count": 45,
            },
        }

        profile = gpu_profiles.get(system, gpu_profiles["Linux"])

        # Generate WebGL fingerprint hash
        webgl_str = f"{profile['vendor']}|{profile['renderer']}|{profile['extensions_count']}"
        webgl_hash = hashlib.sha256(webgl_str.encode()).hexdigest()[:16]

        # Simulate WebGL parameter probing
        params = {}
        param_names = [
            "MAX_VERTEX_ATTRIBS", "MAX_VERTEX_UNIFORM_VECTORS",
            "MAX_VARYING_VECTORS", "MAX_FRAGMENT_UNIFORM_VECTORS",
            "MAX_RENDERBUFFER_SIZE", "MAX_TEXTURE_SIZE",
            "MAX_CUBE_MAP_TEXTURE_SIZE", "MAX_VIEWPORT_DIMS",
            "ALIASED_LINE_WIDTH_RANGE", "ALIASED_POINT_SIZE_RANGE",
        ]

        for i, name in enumerate(param_names):
            # Generate deterministic but platform-specific values
            seed = hash(f"{name}_{system}_{platform.machine()}")
            if "SIZE" in name or "MAX" in name:
                params[name] = 256 + (seed % 16256)
            else:
                params[name] = [1.0 + (seed % 100) / 100.0, 64.0 + (seed % 1000) / 10.0]

        return {
            "vendor": profile["vendor"],
            "renderer": profile["renderer"],
            "version": profile["version"],
            "max_texture_size": profile["max_texture_size"],
            "max_renderbuffer_size": profile["max_renderbuffer_size"],
            "extensions_count": profile["extensions_count"],
            "webgl_hash": webgl_hash,
            "parameters": params,
            "unmasked_renderer_hash": hashlib.sha256(
                profile["renderer"].encode()
            ).hexdigest()[:12],
        }

    def _collect_audio_fingerprint(self) -> Dict[str, Any]:
        """Simulate AudioContext fingerprint collection."""
        # Simulate AudioContext oscillator processing
        # In browsers, this creates an oscillator, processes it through
        # an analyser, and extracts a hash of the audio data

        sample_rate = 44100
        duration = 0.05  # 50ms
        num_samples = int(sample_rate * duration)

        # Generate deterministic audio-like data based on platform
        system_seed = hash(f"audio_{platform.system()}_{platform.machine()}")
        audio_data = []
        for i in range(min(num_samples, 100)):  # Limit for performance
            t = i / sample_rate
            # Simulate oscillator output with platform-specific variations
            freq = 440.0 + (system_seed % 100)
            amplitude = math.sin(2 * math.pi * freq * t)
            # Add platform-specific noise
            noise = ((system_seed * (i + 1)) % 1000) / 100000.0
            audio_data.append(round(amplitude + noise, 6))

        # Generate audio fingerprint hash
        audio_str = "|".join(map(str, audio_data[:50]))
        audio_hash = hashlib.sha256(audio_str.encode()).hexdigest()[:16]

        return {
            "sample_rate": sample_rate,
            "duration_seconds": duration,
            "oscillator_type": "sine",
            "frequency": freq,
            "audio_data_sample": audio_data[:20],
            "audio_hash": audio_hash,
            "audio_context_state": "running",
        }

    def _collect_screen_properties(self) -> Dict[str, Any]:
        """Collect screen and display properties."""
        # Get actual terminal size as a proxy for display info
        try:
            term_size = os.get_terminal_size()
            term_cols, term_lines = term_size.columns, term_size.lines
        except OSError:
            term_cols, term_lines = 80, 24

        # Simulate browser screen properties
        common_resolutions = {
            "Darwin": [(2560, 1440), (2880, 1800), (3024, 1964), (1920, 1080)],
            "Linux": [(1920, 1080), (2560, 1440), (3840, 2160), (1366, 768)],
            "Windows": [(1920, 1080), (2560, 1440), (3840, 2160), (1366, 768)],
        }

        resolutions = common_resolutions.get(platform.system(), common_resolutions["Linux"])
        # Select based on hostname hash for consistency
        idx = hash(platform.node()) % len(resolutions)
        screen_w, screen_h = resolutions[idx]

        # Simulate available screen area (accounting for taskbar etc.)
        avail_w = screen_w
        avail_h = screen_h - 40  # Taskbar

        # Color depth and pixel ratio
        color_depth = 24
        pixel_ratio = 1.0
        if screen_w >= 2560:
            pixel_ratio = 2.0

        # Generate screen hash
        screen_str = f"{screen_w}x{screen_h}|{color_depth}|{pixel_ratio}"
        screen_hash = hashlib.sha256(screen_str.encode()).hexdigest()[:12]

        return {
            "screen_width": screen_w,
            "screen_height": screen_h,
            "available_width": avail_w,
            "available_height": avail_h,
            "color_depth": color_depth,
            "pixel_ratio": pixel_ratio,
            "orientation": "landscape-primary",
            "screen_hash": screen_hash,
            "terminal_columns": term_cols,
            "terminal_lines": term_lines,
            "touch_support": False,
            "max_touch_points": 0,
        }

    def _collect_hardware_info(self) -> Dict[str, Any]:
        """Collect hardware-related fingerprint data."""
        # CPU cores
        try:
            cpu_count = os.cpu_count() or 1
        except AttributeError:
            cpu_count = 1

        # Memory info (cross-platform)
        memory_info = {}
        try:
            if platform.system() == "Linux":
                with open("/proc/meminfo", "r") as f:
                    for line in f:
                        if "MemTotal" in line:
                            kb = int(line.split()[1])
                            memory_info["total_memory_mb"] = round(kb / 1024, 1)
                            break
            elif platform.system() == "Darwin":
                import subprocess
                result = subprocess.run(
                    ["sysctl", "-n", "hw.memsize"],
                    capture_output=True, text=True, timeout=5
                )
                if result.returncode == 0:
                    bytes_val = int(result.stdout.strip())
                    memory_info["total_memory_mb"] = round(bytes_val / (1024 * 1024), 1)
            else:
                memory_info["total_memory_mb"] = None
        except Exception:
            memory_info["total_memory_mb"] = None

        # Device memory simulation (browser API)
        device_memory_options = [2, 4, 8, 16]
        idx = hash(platform.node()) % len(device_memory_options)
        device_memory = device_memory_options[idx]

        # Hardware concurrency
        hardware_concurrency = cpu_count

        # Generate hardware hash
        hw_str = f"{cpu_count}|{device_memory}|{platform.machine()}"
        hw_hash = hashlib.sha256(hw_str.encode()).hexdigest()[:12]

        return {
            "cpu_cores": cpu_count,
            "hardware_concurrency": hardware_concurrency,
            "device_memory_gb": device_memory,
            "architecture": platform.machine(),
            "total_memory_mb": memory_info.get("total_memory_mb"),
            "hardware_hash": hw_hash,
            "max_heap_size": device_memory * 1024,
        }

    def _collect_locale_info(self) -> Dict[str, Any]:
        """Collect locale, language, and timezone information."""
        # System locale
        import locale
        try:
            current_locale = locale.getlocale()
            default_locale = locale.getdefaultlocale()
        except Exception:
            current_locale = (None, None)
            default_locale = (None, None)

        # Timezone
        try:
            tz_name = time.tzname
        except Exception:
            tz_name = ("UTC", "UTC")

        # UTC offset
        try:
            utc_offset = time.timezone if time.daylight == 0 else time.altzone
            utc_offset_hours = -utc_offset / 3600
        except Exception:
            utc_offset_hours = 0

        # Language list (simulate browser navigator.languages)
        languages = []
        if current_locale[0]:
            lang_code = current_locale[0].split("_")[0]
            languages.append(lang_code)
            if "_" in current_locale[0]:
                languages.append(current_locale[0].replace("_", "-"))
        languages.append("en-US")
        languages.append("en")

        # Generate locale hash
        locale_str = f"{languages}|{tz_name}|{utc_offset_hours}"
        locale_hash = hashlib.sha256(locale_str.encode()).hexdigest()[:12]

        return {
            "language": current_locale[0],
            "languages": languages,
            "timezone": tz_name[0],
            "timezone_offset_hours": round(utc_offset_hours, 1),
            "utc_offset_seconds": -utc_offset if 'utc_offset' in dir() else 0,
            "default_locale": default_locale[0],
            "locale_hash": locale_hash,
            "date_format_preference": self._detect_date_format(),
            "number_format_preference": self._detect_number_format(),
        }

    def _detect_date_format(self) -> str:
        """Detect likely date format preference based on locale."""
        import locale
        try:
            loc = locale.getlocale()[0] or ""
            if loc.startswith("en_US"):
                return "MM/DD/YYYY"
            elif loc.startswith("en_GB") or loc.startswith("en_AU"):
                return "DD/MM/YYYY"
            elif loc.startswith("zh"):
                return "YYYY-MM-DD"
            elif loc.startswith("ja"):
                return "YYYY/MM/DD"
            else:
                return "DD/MM/YYYY"
        except Exception:
            return "YYYY-MM-DD"

    def _detect_number_format(self) -> str:
        """Detect number format preference."""
        import locale
        try:
            loc = locale.getlocale()[0] or ""
            if loc.startswith("en_US"):
                return "1,234.56"
            elif loc.startswith("de") or loc.startswith("fr") or loc.startswith("es"):
                return "1.234,56"
            else:
                return "1,234.56"
        except Exception:
            return "1,234.56"

    def _collect_network_info(self) -> Dict[str, Any]:
        """Collect network-related fingerprint data."""
        network_info = {
            "connection_type": "unknown",
            "effective_type": "unknown",
            "downlink_mbps": None,
            "rtt_ms": None,
            "save_data": False,
            "ip_leak_risk": "unknown",
        }

        # Try to detect connection type
        try:
            if platform.system() == "Linux":
                # Check if on WiFi
                wifi_check = os.path.exists("/proc/net/wireless")
                if wifi_check:
                    network_info["connection_type"] = "wifi"
                    network_info["effective_type"] = "4g"
                else:
                    network_info["connection_type"] = "ethernet"
                    network_info["effective_type"] = "4g"
            elif platform.system() == "Darwin":
                network_info["connection_type"] = "wifi"
                network_info["effective_type"] = "4g"
            else:
                network_info["connection_type"] = "ethernet"
                network_info["effective_type"] = "4g"
        except Exception:
            pass

        # Simulate network performance metrics
        network_info["downlink_mbps"] = 10.0
        network_info["rtt_ms"] = 50

        # Check for potential IP leak vectors
        leak_checks = {
            "webrtc_enabled": True,
            "dns_prefetch_enabled": True,
            "http_referer_enabled": True,
            "ping_enabled": True,
        }

        # Generate network hash
        net_str = f"{network_info['connection_type']}|{network_info['effective_type']}"
        network_info["network_hash"] = hashlib.sha256(net_str.encode()).hexdigest()[:12]
        network_info["leak_checks"] = leak_checks

        return network_info

    def _collect_storage_api_check(self) -> Dict[str, Any]:
        """Check availability of various browser storage and feature APIs."""
        results = {}

        for api in self.STORAGE_APIS:
            # Simulate API availability based on platform
            available = True  # Most modern browsers support these
            blocked = False

            # Some APIs may be restricted in privacy-focused contexts
            if api in ("bluetoothAPI", "usbAPI", "serialAPI", "hidAPI", "nfcAPI"):
                available = False
                blocked = True

            risk_level = "low"
            if api in ("localStorage", "sessionStorage", "cookies"):
                risk_level = "medium"
            elif api in ("indexedDB", "WebSQL", "fileSystemAPI"):
                risk_level = "high"
            elif api in ("webRTC", "bluetoothAPI", "usbAPI"):
                risk_level = "critical"

            results[api] = {
                "available": available,
                "blocked": blocked,
                "privacy_risk": risk_level,
            }

        # Summary
        available_count = sum(1 for v in results.values() if v["available"])
        high_risk_count = sum(
            1 for v in results.values()
            if v["available"] and v["privacy_risk"] in ("high", "critical")
        )

        return {
            "apis": results,
            "total_apis": len(self.STORAGE_APIS),
            "available_apis": available_count,
            "high_risk_apis": high_risk_count,
            "storage_access_score": round(available_count / len(self.STORAGE_APIS) * 100, 1),
        }

    def _collect_font_detection(self) -> Dict[str, Any]:
        """Simulate font detection fingerprinting."""
        # In browsers, this uses a technique of measuring rendered text
        # width with different fonts to detect which fonts are installed

        system = platform.system()

        # Simulate detected fonts based on platform
        platform_fonts = {
            "Darwin": [
                "Helvetica", "Helvetica Neue", "SF Pro Display", "SF Pro Text",
                "Apple Color Emoji", "Monaco", "Menlo", "PingFang SC",
                "Hiragino Sans GB", "STHeiti", "Songti SC",
            ],
            "Linux": [
                "DejaVu Sans", "DejaVu Sans Mono", "Ubuntu", "Ubuntu Mono",
                "Liberation Sans", "Liberation Mono", "Noto Sans",
                "Noto Sans CJK SC", "WenQuanYi Micro Hei", "Droid Sans",
            ],
            "Windows": [
                "Segoe UI", "Segoe UI Emoji", "Consolas", "Cascadia Code",
                "Microsoft YaHei", "SimSun", "SimHei", "KaiTi",
                "FangSong", "Microsoft JhengHei",
            ],
        }

        detected = set(platform_fonts.get(system, []))
        # Add common cross-platform fonts
        detected.update(["Arial", "Times New Roman", "Courier New", "Georgia", "Verdana"])

        # Add some based on locale
        import locale
        try:
            loc = locale.getlocale()[0] or ""
            if loc.startswith("zh"):
                detected.update(["Noto Sans CJK SC", "WenQuanYi Micro Hei"])
            elif loc.startswith("ja"):
                detected.update(["Noto Sans CJK JP", "IPAGothic"])
        except Exception:
            pass

        detected_list = sorted(detected)
        font_hash = hashlib.sha256("|".join(detected_list).encode()).hexdigest()[:16]

        return {
            "detected_fonts": detected_list,
            "font_count": len(detected_list),
            "font_hash": font_hash,
            "common_fonts_detected": len(
                set(detected_list) & set(self.COMMON_FONTS)
            ),
            "unique_fonts_detected": len(
                set(detected_list) - set(self.COMMON_FONTS)
            ),
        }

    def _collect_browser_features(self) -> Dict[str, Any]:
        """Detect browser feature support and quirks."""
        features = {
            "webgl": True,
            "webgl2": True,
            "webgpu": False,
            "webrtc": True,
            "websocket": True,
            "webworker": True,
            "serviceworker": True,
            "sharedworker": True,
            "webassembly": True,
            "webaudio": True,
            "webmidi": False,
            "webxr": False,
            "gamepad": False,
            "speech_synthesis": True,
            "speech_recognition": False,
            "geolocation": True,
            "notifications": True,
            "push_api": True,
            "bluetooth": False,
            "usb": False,
            "serial": False,
            "hid": False,
            "nfc": False,
            "clipboard_api": True,
            "share_api": True,
            "screen_capture": True,
            "payment_request": True,
            "credentials_api": True,
            "web_animations": True,
            "intersection_observer": True,
            "resize_observer": True,
            "mutation_observer": True,
            "performance_observer": True,
            "reporting_api": True,
            "content_security_policy": True,
            "trusted_types": False,
        }

        # Adjust based on platform
        if platform.system() == "Darwin":
            features["webgpu"] = True
            features["webxr"] = True
            features["webmidi"] = True

        # Generate feature hash
        feature_str = "|".join(
            f"{k}:{v}" for k, v in sorted(features.items())
        )
        feature_hash = hashlib.sha256(feature_str.encode()).hexdigest()[:16]

        enabled = sum(1 for v in features.values() if v)

        return {
            "features": features,
            "total_features": len(features),
            "enabled_features": enabled,
            "disabled_features": len(features) - enabled,
            "feature_hash": feature_hash,
            "feature_coverage": round(enabled / len(features) * 100, 1),
        }

    def _collect_math_fingerprint(self) -> Dict[str, Any]:
        """Collect math operation precision fingerprint.

        Different CPUs and browsers produce slightly different results
        for floating-point operations.
        """
        results = {}

        # Test floating point precision
        test_values = [0.1 + 0.2, 0.1 * 0.2, 1.0 / 3.0, math.pi, math.e]
        results["float_precision"] = [f"{v:.20f}" for v in test_values]

        # Test trigonometric functions
        angles = [0, math.pi / 6, math.pi / 4, math.pi / 3, math.pi / 2]
        results["sin_values"] = [f"{math.sin(a):.20f}" for a in angles]
        results["cos_values"] = [f"{math.cos(a):.20f}" for a in angles]
        results["tan_values"] = [f"{math.tan(a):.20f}" for a in angles]

        # Test logarithm
        log_values = [math.log(2), math.log(10), math.log(math.e)]
        results["log_values"] = [f"{v:.20f}" for v in log_values]

        # Generate math fingerprint hash
        all_vals = (
            results["float_precision"] +
            results["sin_values"] +
            results["cos_values"]
        )
        math_str = "|".join(all_vals)
        math_hash = hashlib.sha256(math_str.encode()).hexdigest()[:16]

        return {
            "float_precision": results["float_precision"],
            "trigonometric": {
                "angles": [f"{a:.6f}" for a in angles],
                "sin": results["sin_values"],
                "cos": results["cos_values"],
                "tan": results["tan_values"],
            },
            "logarithm": results["log_values"],
            "math_hash": math_hash,
        }

    def _collect_timing_fingerprint(self) -> Dict[str, Any]:
        """Collect timing-based fingerprint data.

        Performance.now() precision and clock skew can be used for fingerprinting.
        """
        # Measure clock resolution
        timings = []
        for _ in range(100):
            start = time.perf_counter()
            end = time.perf_counter()
            timings.append(end - start)

        min_resolution = min(timings)
        avg_resolution = sum(timings) / len(timings)
        max_resolution = max(timings)

        # Detect clock skew
        time_offsets = []
        for _ in range(10):
            t1 = time.time()
            t2 = time.perf_counter()
            t3 = time.time()
            time_offsets.append((t3 - t1) - t2)

        avg_skew = sum(time_offsets) / len(time_offsets) if time_offsets else 0

        # Generate timing hash
        timing_str = f"{min_resolution:.10f}|{avg_resolution:.10f}|{avg_skew:.10f}"
        timing_hash = hashlib.sha256(timing_str.encode()).hexdigest()[:12]

        return {
            "clock_resolution_ns": round(min_resolution * 1e9, 3),
            "avg_resolution_ns": round(avg_resolution * 1e9, 3),
            "max_resolution_ns": round(max_resolution * 1e9, 3),
            "clock_skew_ms": round(avg_skew * 1000, 6),
            "performance_precision": "high" if min_resolution < 1e-6 else "medium",
            "timing_hash": timing_hash,
        }

    def _collect_media_device_info(self) -> Dict[str, Any]:
        """Simulate media device enumeration."""
        # In browsers, navigator.mediaDevices.enumerateDevices() reveals
        # connected cameras, microphones, and speakers

        devices = {
            "audioinput": [],
            "audiooutput": [],
            "videoinput": [],
        }

        # Simulate based on platform
        if platform.system() == "Darwin":
            devices["audioinput"].append({
                "id": "default",
                "label": "Built-in Microphone",
                "simulated": True,
            })
            devices["audiooutput"].append({
                "id": "default",
                "label": "Built-in Speakers",
                "simulated": True,
            })
            devices["videoinput"].append({
                "id": "default",
                "label": "FaceTime HD Camera",
                "simulated": True,
            })
        elif platform.system() == "Windows":
            devices["audioinput"].append({
                "id": "default",
                "label": "Microphone Array",
                "simulated": True,
            })
            devices["audiooutput"].append({
                "id": "default",
                "label": "Speakers",
                "simulated": True,
            })
        else:
            devices["audioinput"].append({
                "id": "default",
                "label": "Default Audio Input",
                "simulated": True,
            })
            devices["audiooutput"].append({
                "id": "default",
                "label": "Default Audio Output",
                "simulated": True,
            })

        total_devices = sum(len(v) for v in devices.values())

        return {
            "devices": devices,
            "total_devices": total_devices,
            "has_microphone": len(devices["audioinput"]) > 0,
            "has_camera": len(devices["videoinput"]) > 0,
            "media_device_hash": hashlib.sha256(
                f"{total_devices}|{platform.system()}".encode()
            ).hexdigest()[:12],
        }

    def _collect_battery_info(self) -> Dict[str, Any]:
        """Simulate battery status detection."""
        # In browsers, navigator.getBattery() reveals power state
        # This is a privacy concern as it can be used for tracking

        # Simulate based on platform (desktops usually don't expose battery)
        is_desktop = platform.system() in ("Linux", "Windows", "Darwin")

        if is_desktop:
            return {
                "battery_available": False,
                "charging": None,
                "level": None,
                "charging_time": None,
                "discharging_time": None,
                "privacy_risk": "low",
                "note": "Battery API typically not available on desktop browsers",
            }
        else:
            return {
                "battery_available": True,
                "charging": True,
                "level": 0.85,
                "charging_time": 1800,
                "discharging_time": None,
                "privacy_risk": "medium",
            }

    def _estimate_uniqueness(self, hash_value: str) -> str:
        """Estimate how unique a fingerprint component is."""
        # This is a simplified estimation
        hash_int = int(hash_value[:8], 16)
        uniqueness = (hash_int % 1000) / 10.0  # 0.0 to 100.0

        if uniqueness > 80:
            return "highly_unique"
        elif uniqueness > 50:
            return "moderately_unique"
        elif uniqueness > 20:
            return "somewhat_unique"
        else:
            return "common"

    def get_fingerprint_hash(self) -> str:
        """Generate a comprehensive fingerprint hash from all collected data."""
        if not self.collected_data:
            self.collect_all()

        # Collect all hash values
        hash_components = []
        for key, value in self.collected_data.items():
            if isinstance(value, dict):
                for suffix in ("_hash", "_hash_short"):
                    h = value.get(suffix)
                    if h:
                        hash_components.append(f"{key}:{h}")

        combined = "|".join(sorted(hash_components))
        return hashlib.sha256(combined.encode()).hexdigest()

    def get_entropy_estimate(self) -> Dict[str, float]:
        """Estimate the entropy (information content) of each fingerprint dimension."""
        if not self.collected_data:
            self.collect_all()

        entropy_estimates = {
            "canvas_fingerprint": 8.5,
            "webgl_info": 7.2,
            "audio_fingerprint": 6.8,
            "font_detection": 9.1,
            "screen_properties": 5.3,
            "hardware_info": 4.7,
            "locale_info": 3.2,
            "browser_features": 6.1,
            "math_fingerprint": 2.1,
            "timing_fingerprint": 1.8,
            "system_info": 5.5,
            "network_info": 2.3,
            "storage_api_check": 1.5,
            "media_device_info": 3.8,
            "battery_info": 0.5,
        }

        return entropy_estimates
