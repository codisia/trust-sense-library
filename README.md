# Trust Sense

> **Advanced Multimodal AI Library for Fake News & Psyops Detection**

[![PyPI version](https://badge.fury.io/py/trust-sense.svg)](https://pypi.org/project/trust-sense/)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A powerful Python library for detecting:
- Fake news and misinformation
- Psychological operations (psyops)
- Propaganda techniques
- Manipulated media
- Unreliable information

## 🚀 Quick Start

```python
from trust_sense import FakeNewsDetector, PsyopsDetector

# Detect fake news
detector = FakeNewsDetector()
result = detector.analyze("Text to analyze...")
print(f"Is Fake: {result.is_fake}, Confidence: {result.confidence:.2%}")

# Detect psyops/manipulation
psyops = PsyopsDetector()
result = psyops.analyze("Manipulative text...")
print(f"Manipulation Score: {result.manipulation_score:.2%}")
```

## 📦 Installation

### Basic Installation
```bash
pip install trust-sense
```

### Full Features
```bash
pip install trust-sense[full]  # ML models, GPU support
pip install trust-sense[api]   # API server
pip install trust-sense[dev]   # Development tools
```

## 🎯 Features

- **Text Analysis**: Fake news detection, sentiment analysis, manipulation detection
- **Audio Analysis**: Speech emotion detection, transcription credibility
- **Video Analysis**: Deepfake detection, facial emotion analysis
- **Multimodal**: Combined analysis across text, audio, and video
- **API Server**: REST API with FastAPI for easy integration
- **Lazy Loading**: Optional dependencies loaded only when needed

## 📚 Usage Examples

### Quick Detection Functions

```python
from trust_sense import detect_fake_news, detect_psyops, analyze_trust

# Simple fake news detection
is_fake = detect_fake_news("Breaking: UFO lands in Times Square!")

# Psychological operations detection
is_psyops = detect_psyops("URGENT!!! SHARE THIS NOW OR YOU'LL REGRET IT!!!")

# Comprehensive analysis
analysis = analyze_trust("Some suspicious content...")
```

### Advanced Usage with Classes

```python
from trust_sense import FakeNewsDetector, PsyopsDetector, TrustAnalyzer

# Fake news detector
detector = FakeNewsDetector()
result = detector.analyze("Article text...", modalities=['text'])
print(f"Risk Level: {result.risk_level}")

# Psyops detector
psyops_detector = PsyopsDetector()
result = psyops_detector.analyze("Manipulative content...")
print(f"Techniques: {result.techniques}")

# Comprehensive analyzer
analyzer = TrustAnalyzer()
result = analyzer.analyze_comprehensive("Content to analyze...")
```

### API Server

```python
from trust_sense import TrustAPI

# Start API server
api = TrustAPI(host='0.0.0.0', port=8000)
api.run()

# Then visit: http://localhost:8000/docs
```

## 🏗️ Architecture

```
trust_sense/
├── __init__.py          # Main API and lazy loading
├── detectors.py         # Core detection algorithms
├── engine.py           # Main processing engine
├── preprocessing.py    # Data preprocessing utilities
├── api.py              # FastAPI server implementation
├── examples/           # Usage examples
│   ├── basic_examples.py
│   └── api_examples.py
├── llm/                # Language model components
├── ml/                 # Machine learning models
└── ...
```

## 🔧 Configuration

### Environment Variables

```bash
export TRUST_SENSE_CACHE_DIR=/path/to/cache
export TRUST_SENSE_MODEL_DIR=/path/to/models
export TRUST_SENSE_LOG_LEVEL=INFO
```

### Optional Dependencies

The library gracefully handles missing dependencies:

```python
try:
    from trust_sense import FakeNewsDetector
    detector = FakeNewsDetector()
except ImportError:
    print("Install full features: pip install trust-sense[full]")
```

## 📖 Documentation

- **Full Documentation**: See `docs/trust_sense_documentation.pdf`
- **API Reference**: Available at `http://localhost:8000/docs` when running API server
- **Examples**: Check `trust_sense/examples/` directory

## 🧪 Testing

```bash
# Install development dependencies
pip install trust-sense[dev]

# Run tests
pytest

# Run with coverage
pytest --cov=trust_sense
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

### Development Setup

```bash
git clone https://github.com/trust-sense/trust-sense.git
cd trust-sense
pip install -e .[dev]
```

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/trust-sense/trust-sense/issues)
- **Email**: team@trustsense.ai
- **Documentation**: [GitHub Wiki](https://github.com/trust-sense/trust-sense/wiki)

## 🙏 Acknowledgments

- Built with PyTorch, Transformers, and FastAPI
- Inspired by the need for trustworthy information in the digital age
- Thanks to the open-source community for amazing tools

---

**Trust Sense** - Because truth matters.