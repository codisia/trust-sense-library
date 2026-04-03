"""
Trust Sense - Advanced Multimodal AI Library for Fake News & Psyops Detection

A powerful Python library for detecting:
- Fake news and misinformation
- Psychological operations (psyops)
- Propaganda techniques
- Manipulated media
- Unreliable information

Quick Start:
    >>> from trust_sense import FakeNewsDetector, PsyopsDetector
    >>> 
    >>> # Detect fake news
    >>> detector = FakeNewsDetector()
    >>> result = detector.analyze("Text to analyze...")
    >>> print(f"Is Fake: {result.is_fake}, Confidence: {result.confidence:.2%}")
    >>> 
    >>> # Detect psyops/manipulation
    >>> psyops = PsyopsDetector()
    >>> result = psyops.analyze("Manipulative text...")
    >>> print(f"Manipulation Score: {result.manipulation_score:.2%}")

Installation:
    pip install trust-sense                    # Basic installation
    pip install trust-sense[full]             # Full features with ML models
    pip install trust-sense[gpu]              # GPU acceleration
    pip install trust-sense[api]              # API server support
    pip install trust-sense[dev]              # Development tools

Documentation: https://github.com/trust-sense/trust-sense
License: MIT
"""

__version__ = "0.1.0"
__author__ = "Trust Sense Team"
__email__ = "team@trustsense.ai"

import warnings
import sys

# ============================================================================
# OPTIONAL DEPENDENCY MANAGEMENT
# ============================================================================

_OPTIONAL_DEPS = {
    'torch': 'torch',
    'transformers': 'transformers',
    'sklearn': 'scikit-learn',
    'cv2': 'opencv-python-headless',
    'PIL': 'pillow',
}

def _check_dependencies():
    """Check and warn about missing optional dependencies"""
    missing = []
    for module, package in _OPTIONAL_DEPS.items():
        try:
            __import__(module)
        except ImportError:
            missing.append(package)
    
    if missing:
        warnings.warn(
            f"Optional dependencies not installed: {', '.join(missing)}. "
            f"For full functionality, run: pip install trust-sense[full]",
            UserWarning,
            stacklevel=2
        )

# Check dependencies on import
_check_dependencies()

# ============================================================================
# IMPORT MAIN DETECTORS (ALWAYS AVAILABLE, WITH GRACEFUL FALLBACK)
# ============================================================================

try:
    from .detectors import (
        FakeNewsDetector,
        PsyopsDetector,
        TrustAnalyzer,
        DetectionResult,
        PsyopsResult,
        ComprehensiveAnalysis,
    )
except ImportError as e:
    warnings.warn(
        f"Could not import detectors: {e}\n"
        f"Install missing dependencies with: pip install trust-sense[full]",
        ImportWarning,
        stacklevel=2
    )
    FakeNewsDetector = None
    PsyopsDetector = None
    TrustAnalyzer = None
    DetectionResult = None
    PsyopsResult = None
    ComprehensiveAnalysis = None

# ============================================================================
# LAZY LOADING FOR ADVANCED COMPONENTS
# ============================================================================

def __getattr__(name: str):
    """
    Lazy import of core advanced components to avoid loading heavy deps.
    
    Supported attributes:
    - TrustEngine: Main processing engine
    - Preprocessor: Data preprocessing module
    - MultimodalModel: ML model for multimodal analysis
    - Trainer: Model training utilities
    - Reasoner: LLM-based reasoning component
    - TrustAPI: FastAPI-based REST API server
    """
    
    if name == 'TrustEngine':
        try:
            from .engine import TrustEngine
            return TrustEngine
        except ImportError as e:
            raise ImportError(
                f"Could not import TrustEngine: {e}\n"
                f"Install with: pip install trust-sense[full]"
            ) from e
    
    elif name == 'Preprocessor':
        try:
            from .preprocessing import Preprocessor
            return Preprocessor
        except ImportError as e:
            raise ImportError(
                f"Could not import Preprocessor: {e}\n"
                f"Install with: pip install trust-sense[full]"
            ) from e
    
    elif name == 'MultimodalModel':
        try:
            from .ml.models import MultimodalModel
            return MultimodalModel
        except ImportError as e:
            raise ImportError(
                f"Could not import MultimodalModel: {e}\n"
                f"Install with: pip install trust-sense[full]"
            ) from e
    
    elif name == 'Trainer':
        try:
            from .ml.training import Trainer
            return Trainer
        except ImportError as e:
            raise ImportError(
                f"Could not import Trainer: {e}\n"
                f"Install with: pip install trust-sense[full]"
            ) from e
    
    elif name == 'Reasoner':
        try:
            from .llm.reasoning import Reasoner
            return Reasoner
        except ImportError as e:
            raise ImportError(
                f"Could not import Reasoner: {e}\n"
                f"Install missing dependencies"
            ) from e
    
    elif name == 'TrustAPI':
        try:
            from .api import TrustAPI
            return TrustAPI
        except ImportError as e:
            raise ImportError(
                f"Could not import TrustAPI: {e}\n"
                f"Install with: pip install trust-sense[api]"
            ) from e
    
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

# ============================================================================
# UTILITY FUNCTIONS (CONVENIENCE SHORTCUTS)
# ============================================================================

def detect_fake_news(text: str, confidence_threshold: float = 0.5) -> bool:
    """
    Quick function to detect fake news in text.
    
    Args:
        text: Text to analyze
        confidence_threshold: Confidence threshold for detection (0-1)
    
    Returns:
        True if fake news detected with sufficient confidence
    
    Raises:
        ImportError: If detectors not available
    
    Example:
        >>> is_fake = detect_fake_news("Breaking: UFO lands in Times Square!")
        >>> print(f"Fake news detected: {is_fake}")
    """
    if FakeNewsDetector is None:
        raise ImportError("FakeNewsDetector not available. Install with: pip install trust-sense[full]")
    
    try:
        detector = FakeNewsDetector()
        result = detector.analyze(text)
        return result.confidence >= confidence_threshold
    except Exception as e:
        warn_msg = f"Error in fake news detection: {e}"
        warnings.warn(warn_msg, RuntimeWarning, stacklevel=2)
        return False


def detect_psyops(text: str, threshold: float = 0.5) -> bool:
    """
    Quick function to detect psychological operations/manipulation in text.
    
    Args:
        text: Text to analyze
        threshold: Manipulation score threshold (0-1)
    
    Returns:
        True if psyops/manipulation detected above threshold
    
    Raises:
        ImportError: If detectors not available
    
    Example:
        >>> is_psyops = detect_psyops("URGENT!!! SHARE THIS NOW OR YOU'LL REGRET IT!!!")
        >>> print(f"Psyops detected: {is_psyops}")
    """
    if PsyopsDetector is None:
        raise ImportError("PsyopsDetector not available. Install with: pip install trust-sense[full]")
    
    try:
        detector = PsyopsDetector()
        result = detector.analyze(text)
        return result.manipulation_score >= threshold
    except Exception as e:
        warn_msg = f"Error in psyops detection: {e}"
        warnings.warn(warn_msg, RuntimeWarning, stacklevel=2)
        return False


def analyze_trust(content: str) -> dict:
    """
    Comprehensive trust analysis of content.
    
    Args:
        content: Content to analyze
    
    Returns:
        Dictionary with fake news, psyops, and credibility scores
    
    Raises:
        ImportError: If analyzer not available
    
    Example:
        >>> analysis = analyze_trust("Some suspicious content...")
        >>> print(f"Risk Level: {analysis.get('risk_level', 'unknown')}")
    """
    if TrustAnalyzer is None:
        raise ImportError("TrustAnalyzer not available. Install with: pip install trust-sense[full]")
    
    try:
        analyzer = TrustAnalyzer()
        result = analyzer.analyze_comprehensive(content)
        
        # Check if it has to_dict method or is already a dict
        if hasattr(result, 'to_dict'):
            return result.to_dict()  # type: ignore
        else:
            return dict(result) if hasattr(result, '__dict__') else result  # type: ignore
    except Exception as e:
        warn_msg = f"Error in trust analysis: {e}"
        warnings.warn(warn_msg, RuntimeWarning, stacklevel=2)
        return {'error': str(e), 'risk_level': 'unknown'}


# ============================================================================
# PUBLIC API
# ============================================================================

__all__ = [
    # Metadata
    '__version__',
    '__author__',
    '__email__',
    
    # Main Detectors (Most Commonly Used)
    'FakeNewsDetector',
    'PsyopsDetector',
    'TrustAnalyzer',
    
    # Result Types
    'DetectionResult',
    'PsyopsResult',
    'ComprehensiveAnalysis',
    
    # Utility Functions
    'detect_fake_news',
    'detect_psyops',
    'analyze_trust',
]

# ============================================================================
# MODULE INFO
# ============================================================================

def _get_module_info():
    """Get information about the trust_sense module"""
    return {
        'name': 'trust-sense',
        'version': __version__,
        'description': 'Advanced Multimodal AI Library for Fake News & Psyops Detection',
        'author': __author__,
        'email': __email__,
        'url': 'https://github.com/trust-sense/trust-sense',
        'python_requires': '>=3.8',
        'available_detectors': [
            'FakeNewsDetector',
            'PsyopsDetector', 
            'TrustAnalyzer',
        ]
    }

# Print helpful message on first import
if __name__ != '__main__':
    import os
    # Only show message if TRUST_SENSE_QUIET env var is not set
    if not os.environ.get('TRUST_SENSE_QUIET'):
        pass  # Suppress verbose output by default
