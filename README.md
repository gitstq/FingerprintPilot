<p align="center">
  <img src="https://img.shields.io/badge/version-v1.0.0-blue.svg" alt="Version" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License" />
  <img src="https://img.shields.io/badge/dependencies-zero-red.svg" alt="Zero Dependencies" />
  <img src="https://img.shields.io/badge/dimensions-15-purple.svg" alt="15 Dimensions" />
</p>

<h1 align="center">🔍 FingerprintPilot</h1>

<p align="center">
  <strong>Lightweight Browser Fingerprint Analysis & Privacy Detection Engine</strong><br/>
  轻量级浏览器指纹分析与隐私检测引擎
</p>

<p align="center">
  <a href="#-english">English</a> ·
  <a href="#-简体中文">简体中文</a> ·
  <a href="#-繁體中文">繁體中文</a>
</p>

---

<a id="-english"></a>

## 🎉 About FingerprintPilot

**FingerprintPilot** is a zero-dependency, lightweight CLI tool that analyzes browser fingerprint dimensions and evaluates your privacy posture. Inspired by the growing concern around browser fingerprinting (as seen in trending projects like CloakBrowser), FingerprintPilot takes a different approach — instead of *hiding* your fingerprint, it helps you **understand** it.

### 🔑 Key Differentiators

- **🔬 15 Fingerprint Dimensions** — Canvas, WebGL, Audio, Fonts, Screen, Hardware, Locale, Network, Storage APIs, Browser Features, Math Precision, Timing, Media Devices, Battery, and System Info
- **🛡️ Privacy Scoring Algorithm** — Weighted entropy-based scoring (0-100) with per-dimension risk assessment
- **📊 Beautiful TUI Dashboard** — Color-coded terminal visualization with animated scanning
- **📄 Multi-Format Reports** — JSON, Markdown, HTML (with CSS styling), and plain text output
- **⚡ Zero Dependencies** — Pure Python standard library, no pip install required
- **🌐 Cross-Platform** — Works on Linux, macOS, and Windows
- **🧠 Entropy Estimation** — Quantifies how much identifying information each dimension reveals

---

## ✨ Core Features

| Feature | Description |
|---------|-------------|
| 🎨 **Canvas Fingerprinting** | Simulates canvas text/shape rendering and generates uniqueness hash |
| 🎮 **WebGL Detection** | Detects GPU renderer, vendor, extensions, and parameter probing |
| 🔊 **Audio Fingerprint** | Analyzes AudioContext oscillator output for platform-specific variations |
| 🔤 **Font Detection** | Identifies installed fonts and calculates fingerprint uniqueness |
| 🖥️ **Screen Properties** | Captures resolution, color depth, pixel ratio, and orientation |
| 💻 **Hardware Profiling** | CPU cores, device memory, architecture detection |
| 🌐 **Locale Analysis** | Language, timezone, date/number format preferences |
| 📡 **Network Info** | Connection type, WebRTC leak detection, DNS prefetch checks |
| 💾 **Storage API Audit** | Checks 16+ browser APIs for privacy risk levels |
| 🔧 **Feature Detection** | 34 browser feature flags analyzed for tracking potential |
| 🔢 **Math Precision** | Floating-point and trigonometric operation fingerprinting |
| ⏱️ **Timing Analysis** | Clock resolution and skew detection |
| 📷 **Media Devices** | Camera, microphone, and speaker enumeration |
| 🔋 **Battery Status** | Battery API availability and privacy risk assessment |
| ⚙️ **System Info** | Platform, architecture, and OS-level fingerprinting |

---

## 🚀 Quick Start

### Requirements

- **Python 3.8+** (no other dependencies needed!)

### Installation

```bash
# Clone the repository
git clone https://github.com/gitstq/FingerprintPilot.git
cd FingerprintPilot

# No pip install needed! Just run directly:
PYTHONPATH=src python3 -m fingerprintpilot scan
```

### One-Line Run

```bash
# Full analysis with TUI dashboard
PYTHONPATH=src python3 -m fingerprintpilot scan

# Quick score check
PYTHONPATH=src python3 -m fingerprintpilot score

# Privacy risks only
PYTHONPATH=src python3 -m fingerprintpilot risks

# Dimension breakdown
PYTHONPATH=src python3 -m fingerprintpilot dims

# Fingerprint hash
PYTHONPATH=src python3 -m fingerprintpilot hash
```

---

## 📖 Detailed Usage Guide

### Full Scan with Report Generation

```bash
# Generate HTML report
PYTHONPATH=src python3 -m fingerprintpilot scan --format html --output report.html

# Generate Markdown report
PYTHONPATH=src python3 -m fingerprintpilot scan --format markdown --output report.md

# Generate JSON report (for programmatic use)
PYTHONPATH=src python3 -m fingerprintpilot scan --format json --output report.json

# Plain text report
PYTHONPATH=src python3 -m fingerprintpilot scan --format text --output report.txt

# Compact one-line output
PYTHONPATH=src python3 -m fingerprintpilot scan --compact

# Skip scanning animation
PYTHONPATH=src python3 -m fingerprintpilot scan --no-animation
```

### Score as JSON (for scripting)

```bash
PYTHONPATH=src python3 -m fingerprintpilot score --json
```

### Compare Two Reports

```bash
PYTHONPATH=src python3 -m fingerprintpilot compare report1.json report2.json
```

### All Commands

| Command | Description |
|---------|-------------|
| `scan` | Full fingerprint analysis with TUI dashboard or report |
| `score` | Show overall privacy score (0-100) |
| `risks` | Show detailed risk assessment |
| `dims` | Show per-dimension privacy scores |
| `hash` | Show comprehensive fingerprint hash |
| `compare` | Compare two JSON reports |

---

## 💡 Design Philosophy & Roadmap

### Design Principles

1. **Zero Dependencies** — We believe privacy tools should have minimal attack surface. No external packages = no supply chain risk.
2. **Transparency** — Every score is explainable. Users can see exactly why each dimension contributes to their fingerprint.
3. **Actionable Insights** — Don't just show problems; provide specific, tool-recommended solutions.
4. **Entropy-Based Scoring** — Privacy scores are weighted by the actual information entropy each dimension reveals, not arbitrary thresholds.

### Roadmap

- [ ] **v1.1** — Real browser integration via Playwright for actual fingerprint collection
- [ ] **v1.2** — Historical tracking (compare fingerprints over time)
- [ ] **v1.3** — Browser extension companion for real-time protection
- [ ] **v2.0** — Machine learning-based fingerprint uniqueness prediction
- [ ] **v2.1** — CI/CD integration for automated privacy audits

---

## 📦 Build & Deployment

### As a Python Package

```bash
# Build the package
python3 -m build

# Install locally
pip install dist/fingerprintpilot-1.0.0-py3-none-any.whl

# After installation, use directly:
fingerprintpilot scan
fp-scan score
```

### Running Tests

```bash
cd FingerprintPilot
PYTHONPATH=src python3 -m unittest discover tests -v
```

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feat/amazing-feature`)
3. **Commit** with conventional commits (`git commit -m 'feat: add amazing feature'`)
4. **Push** to your branch (`git push origin feat/amazing-feature`)
5. **Open** a Pull Request

### Commit Convention

| Prefix | Description |
|--------|-------------|
| `feat:` | New feature |
| `fix:` | Bug fix |
| `docs:` | Documentation update |
| `refactor:` | Code refactoring |
| `test:` | Test additions/updates |
| `chore:` | Maintenance tasks |

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<a id="-简体中文"></a>

## 🎉 项目介绍

**FingerprintPilot** 是一款零依赖、轻量级的浏览器指纹分析与隐私检测命令行工具。灵感来源于日益增长的浏览器指纹追踪担忧（如 GitHub Trending 上的 CloakBrowser），FingerprintPilot 采取了不同的思路——不是帮你**隐藏**指纹，而是帮你**理解**它。

### 🔑 核心差异化亮点

- **🔬 15大指纹维度** — Canvas、WebGL、Audio、字体、屏幕、硬件、语言环境、网络、存储API、浏览器特性、数学精度、时钟计时、媒体设备、电池、系统信息
- **🛡️ 隐私评分算法** — 基于信息熵的加权评分（0-100分），附带逐维度风险评估
- **📊 精美TUI仪表盘** — 彩色终端可视化，带扫描动画效果
- **📄 多格式报告** — 支持 JSON、Markdown、HTML（含CSS样式）、纯文本输出
- **⚡ 零外部依赖** — 纯Python标准库实现，无需pip安装任何包
- **🌐 跨平台兼容** — 完美支持 Linux、macOS 和 Windows
- **🧠 熵值估算** — 量化每个维度泄露的身份识别信息量

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🎨 **Canvas指纹** | 模拟Canvas文本/图形渲染，生成唯一性哈希 |
| 🎮 **WebGL检测** | 检测GPU渲染器、厂商、扩展及参数探测 |
| 🔊 **音频指纹** | 分析AudioContext振荡器输出的平台特异性差异 |
| 🔤 **字体检测** | 识别已安装字体并计算指纹唯一性 |
| 🖥️ **屏幕属性** | 采集分辨率、色深、像素比和方向信息 |
| 💻 **硬件画像** | CPU核心数、设备内存、架构检测 |
| 🌐 **语言环境分析** | 语言、时区、日期/数字格式偏好 |
| 📡 **网络信息** | 连接类型、WebRTC泄漏检测、DNS预取检查 |
| 💾 **存储API审计** | 检查16+浏览器API的隐私风险等级 |
| 🔧 **特性检测** | 分析34项浏览器功能标志的追踪潜力 |
| 🔢 **数学精度** | 浮点数和三角函数运算指纹 |
| ⏱️ **时钟分析** | 时钟分辨率和偏移检测 |
| 📷 **媒体设备** | 摄像头、麦克风和扬声器枚举 |
| 🔋 **电池状态** | 电池API可用性及隐私风险评估 |
| ⚙️ **系统信息** | 平台、架构和操作系统级指纹 |

---

## 🚀 快速开始

### 环境要求

- **Python 3.8+**（无需其他任何依赖！）

### 安装

```bash
# 克隆仓库
git clone https://github.com/gitstq/FingerprintPilot.git
cd FingerprintPilot

# 无需pip安装！直接运行：
PYTHONPATH=src python3 -m fingerprintpilot scan
```

### 一键运行

```bash
# 完整分析 + TUI仪表盘
PYTHONPATH=src python3 -m fingerprintpilot scan

# 快速查看隐私评分
PYTHONPATH=src python3 -m fingerprintpilot score

# 仅查看风险项
PYTHONPATH=src python3 -m fingerprintpilot risks

# 维度评分详情
PYTHONPATH=src python3 -m fingerprintpilot dims

# 指纹哈希
PYTHONPATH=src python3 -m fingerprintpilot hash
```

---

## 📖 详细使用指南

### 生成报告

```bash
# 生成HTML报告
PYTHONPATH=src python3 -m fingerprintpilot scan --format html --output report.html

# 生成Markdown报告
PYTHONPATH=src python3 -m fingerprintpilot scan --format markdown --output report.md

# 生成JSON报告（适合程序化处理）
PYTHONPATH=src python3 -m fingerprintpilot scan --format json --output report.json

# 纯文本报告
PYTHONPATH=src python3 -m fingerprintpilot scan --format text --output report.txt

# 紧凑单行输出
PYTHONPATH=src python3 -m fingerprintpilot scan --compact

# 跳过扫描动画
PYTHONPATH=src python3 -m fingerprintpilot scan --no-animation
```

### JSON格式评分（适合脚本集成）

```bash
PYTHONPATH=src python3 -m fingerprintpilot score --json
```

### 对比两份报告

```bash
PYTHONPATH=src python3 -m fingerprintpilot compare report1.json report2.json
```

### 所有命令

| 命令 | 描述 |
|------|------|
| `scan` | 完整指纹分析，支持TUI仪表盘或报告输出 |
| `score` | 显示总体隐私评分（0-100） |
| `risks` | 显示详细风险评估 |
| `dims` | 显示各维度隐私评分 |
| `hash` | 显示综合指纹哈希 |
| `compare` | 对比两份JSON报告 |

---

## 💡 设计思路与迭代规划

### 设计理念

1. **零依赖** — 隐私工具应具有最小的攻击面。无外部包 = 无供应链风险
2. **透明可解释** — 每一项评分都有据可查，用户可精确了解各维度的贡献
3. **可操作的洞察** — 不仅展示问题，还提供具体的、工具推荐级别的解决方案
4. **基于熵的评分** — 隐私评分按各维度实际泄露的信息熵加权，而非任意阈值

### 迭代规划

- [ ] **v1.1** — 通过Playwright实现真实浏览器指纹采集
- [ ] **v1.2** — 历史追踪功能（对比不同时间的指纹变化）
- [ ] **v1.3** — 浏览器扩展伴侣，实时隐私保护
- [ ] **v2.0** — 基于机器学习的指纹唯一性预测
- [ ] **v2.1** — CI/CD集成，自动化隐私审计

---

## 📦 打包与部署

### 作为Python包

```bash
# 构建包
python3 -m build

# 本地安装
pip install dist/fingerprintpilot-1.0.0-py3-none-any.whl

# 安装后直接使用：
fingerprintpilot scan
fp-scan score
```

### 运行测试

```bash
cd FingerprintPilot
PYTHONPATH=src python3 -m unittest discover tests -v
```

---

## 🤝 贡献指南

欢迎贡献！请遵循以下规范：

1. **Fork** 本仓库
2. **创建** 功能分支（`git checkout -b feat/amazing-feature`）
3. **提交** 使用Angular提交规范（`git commit -m 'feat: 新增某功能'`）
4. **推送** 到你的分支（`git push origin feat/amazing-feature`）
5. **发起** Pull Request

### 提交规范

| 前缀 | 描述 |
|------|------|
| `feat:` | 新功能 |
| `fix:` | 修复问题 |
| `docs:` | 文档更新 |
| `refactor:` | 代码重构 |
| `test:` | 测试用例 |
| `chore:` | 维护任务 |

---

## 📄 开源协议

本项目基于 **MIT 协议** 开源 — 详见 [LICENSE](LICENSE) 文件。

---

<a id="-繁體中文"></a>

## 🎉 專案介紹

**FingerprintPilot** 是一款零依賴、輕量級的瀏覽器指紋分析與隱私偵測命令列工具。靈感來源於日益增長的瀏覽器指紋追蹤擔憂（如 GitHub Trending 上的 CloakBrowser），FingerprintPilot 採取了不同的思路——不是幫你**隱藏**指紋，而是幫你**理解**它。

### 🔑 核心差異化亮點

- **🔬 15大指紋維度** — Canvas、WebGL、Audio、字型、螢幕、硬體、語言環境、網路、儲存API、瀏覽器特性、數學精度、時鐘計時、媒體設備、電池、系統資訊
- **🛡️ 隱私評分演算法** — 基於資訊熵的加權評分（0-100分），附帶逐維度風險評估
- **📊 精美TUI儀表板** — 彩色終端視覺化，帶掃描動畫效果
- **📄 多格式報告** — 支援 JSON、Markdown、HTML（含CSS樣式）、純文字輸出
- **⚡ 零外部依賴** — 純Python標準函式庫實現，無需pip安裝任何套件
- **🌐 跨平台相容** — 完美支援 Linux、macOS 和 Windows
- **🧠 熵值估算** — 量化每個維度洩露的身份識別資訊量

---

## ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 🎨 **Canvas指紋** | 模擬Canvas文字/圖形渲染，生成唯一性雜湊 |
| 🎮 **WebGL偵測** | 偵測GPU渲染器、廠商、擴充及參數探測 |
| 🔊 **音訊指紋** | 分析AudioContext振盪器輸出的平台特異性差異 |
| 🔤 **字型偵測** | 識別已安裝字型並計算指紋唯一性 |
| 🖥️ **螢幕屬性** | 採集解析度、色深、像素比和方向資訊 |
| 💻 **硬體畫像** | CPU核心數、裝置記憶體、架構偵測 |
| 🌐 **語言環境分析** | 語言、時區、日期/數字格式偏好 |
| 📡 **網路資訊** | 連線類型、WebRTC洩漏偵測、DNS預取檢查 |
| 💾 **儲存API審計** | 檢查16+瀏覽器API的隱私風險等級 |
| 🔧 **特性偵測** | 分析34項瀏覽器功能標誌的追蹤潛力 |
| 🔢 **數學精度** | 浮點數和三角函數運算指紋 |
| ⏱️ **時鐘分析** | 時鐘解析度和偏移偵測 |
| 📷 **媒體設備** | 攝影機、麥克風和揚聲器列舉 |
| 🔋 **電池狀態** | 電池API可用性及隱私風險評估 |
| ⚙️ **系統資訊** | 平台、架構和作業系統級指紋 |

---

## 🚀 快速開始

### 環境需求

- **Python 3.8+**（無需其他任何依賴！）

### 安裝

```bash
# 複製仓库
git clone https://github.com/gitstq/FingerprintPilot.git
cd FingerprintPilot

# 無需pip安裝！直接執行：
PYTHONPATH=src python3 -m fingerprintpilot scan
```

### 一鍵執行

```bash
# 完整分析 + TUI儀表板
PYTHONPATH=src python3 -m fingerprintpilot scan

# 快速查看隱私評分
PYTHONPATH=src python3 -m fingerprintpilot score

# 僅查看風險項
PYTHONPATH=src python3 -m fingerprintpilot risks

# 維度評分詳情
PYTHONPATH=src python3 -m fingerprintpilot dims

# 指紋雜湊
PYTHONPATH=src python3 -m fingerprintpilot hash
```

---

## 📖 詳細使用指南

### 產生報告

```bash
# 產生HTML報告
PYTHONPATH=src python3 -m fingerprintpilot scan --format html --output report.html

# 產生Markdown報告
PYTHONPATH=src python3 -m fingerprintpilot scan --format markdown --output report.md

# 產生JSON報告（適合程式化處理）
PYTHONPATH=src python3 -m fingerprintpilot scan --format json --output report.json

# 純文字報告
PYTHONPATH=src python3 -m fingerprintpilot scan --format text --output report.txt

# 緊湊單行輸出
PYTHONPATH=src python3 -m fingerprintpilot scan --compact

# 跳過掃描動畫
PYTHONPATH=src python3 -m fingerprintpilot scan --no-animation
```

### JSON格式評分（適合腳本整合）

```bash
PYTHONPATH=src python3 -m fingerprintpilot score --json
```

### 對比兩份報告

```bash
PYTHONPATH=src python3 -m fingerprintpilot compare report1.json report2.json
```

### 所有命令

| 命令 | 描述 |
|------|------|
| `scan` | 完整指紋分析，支援TUI儀表板或報告輸出 |
| `score` | 顯示總體隱私評分（0-100） |
| `risks` | 顯示詳細風險評估 |
| `dims` | 顯示各維度隱私評分 |
| `hash` | 顯示綜合指紋雜湊 |
| `compare` | 對比兩份JSON報告 |

---

## 💡 設計思路與迭代規劃

### 設計理念

1. **零依賴** — 隱私工具應具有最小的攻擊面。無外部套件 = 無供應鏈風險
2. **透明可解釋** — 每一項評分都有據可查，使用者可精確了解各維度的貢獻
3. **可操作的洞察** — 不僅展示問題，還提供具體的、工具推薦級別的解決方案
4. **基於熵的評分** — 隱私評分按各維度實際洩漏的資訊熵加權，而非任意閾值

### 迭代規劃

- [ ] **v1.1** — 透過Playwright實現真實瀏覽器指紋採集
- [ ] **v1.2** — 歷史追蹤功能（對比不同時間的指紋變化）
- [ ] **v1.3** — 瀏覽器擴充功能伴侶，即時隱私保護
- [ ] **v2.0** — 基於機器學習的指紋唯一性預測
- [ ] **v2.1** — CI/CD整合，自動化隱私審計

---

## 📦 打包與部署

### 作為Python套件

```bash
# 建構套件
python3 -m build

# 本地安裝
pip install dist/fingerprintpilot-1.0.0-py3-none-any.whl

# 安裝後直接使用：
fingerprintpilot scan
fp-scan score
```

### 執行測試

```bash
cd FingerprintPilot
PYTHONPATH=src python3 -m unittest discover tests -v
```

---

## 🤝 貢獻指南

歡迎貢獻！請遵循以下規範：

1. **Fork** 本倉庫
2. **建立** 功能分支（`git checkout -b feat/amazing-feature`）
3. **提交** 使用Angular提交規範（`git commit -m 'feat: 新增某功能'`）
4. **推送** 到你的分支（`git push origin feat/amazing-feature`）
5. **發起** Pull Request

### 提交規範

| 前綴 | 描述 |
|------|------|
| `feat:` | 新功能 |
| `fix:` | 修復問題 |
| `docs:` | 文件更新 |
| `refactor:` | 程式碼重構 |
| `test:` | 測試用例 |
| `chore:` | 維護任務 |

---

## 📄 開源協議

本專案基於 **MIT 協議** 開源 — 詳見 [LICENSE](LICENSE) 檔案。

---

<p align="center">
  <strong>Built with ❤️ by FingerprintPilot Team</strong><br/>
  <sub>Zero Dependencies. Pure Python. Privacy First.</sub>
</p>
