"""
High-level API for Fake News and Psyops Detection

Provides easy-to-use detector classes for:
- Fake News Detection
- Psychological Operations (Psyops) Detection  
- Misinformation Detection
- Trust Analysis
"""

from typing import Dict, Any, List, Optional, Union
from dataclasses import dataclass, asdict
import logging

from .engine import TrustEngine

logger = logging.getLogger(__name__)


@dataclass
class DetectionResult:
    """Result of a detection analysis"""
    is_fake: bool
    confidence: float
    score: float
    risk_level: str  # 'low', 'medium', 'high', 'critical'
    risk_factors: List[str]
    credibility_indicators: Dict[str, float]
    explanation: str
    metadata: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        """Convert result to dictionary"""
        return asdict(self)

    def __str__(self) -> str:
        return f"DetectionResult(fake={self.is_fake}, confidence={self.confidence:.2%}, risk={self.risk_level})"


class FakeNewsDetector:
    """
    Detector for identifying fake news and misinformation in text, images, and videos.
    
    Example:
        >>> detector = FakeNewsDetector()
        >>> result = detector.analyze("Breaking: Local politician announces...")
        >>> print(f"Is Fake: {result.is_fake}")
        >>> print(f"Confidence: {result.confidence:.2%}")
        >>> print(f"Explanation: {result.explanation}")
    """

    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize the Fake News Detector.
        
        Args:
            model_path: Path to pre-trained model (optional)
        """
        self.engine = TrustEngine({
            'model_path': model_path,
            'detection_type': 'fake_news'
        })
        logger.info("FakeNewsDetector initialized")

    def analyze(
        self,
        content: Union[str, Dict[str, Any]],
        modalities: Optional[List[str]] = None,
    ) -> DetectionResult:
        """
        Analyze content for fake news indicators.
        
        Args:
            content: Text content or dict with 'text', 'image', 'video' keys
            modalities: List of modalities to analyze ['text', 'image', 'video', 'audio']
            
        Returns:
            DetectionResult with analysis outcome
        """
        if isinstance(content, str):
            content = {'text': content}

        if modalities is None:
            modalities = ['text']
            if 'image' in content:
                modalities.append('image')
            if 'video' in content:
                modalities.append('video')
            if 'audio' in content:
                modalities.append('audio')

        try:
            result = self.engine.analyze_content(content, modalities)
            return self._format_result(result)
        except Exception as e:
            logger.error(f"Analysis error: {e}")
            return self._error_result(str(e))

    def analyze_batch(
        self,
        contents: List[Union[str, Dict[str, Any]]],
        modalities: Optional[List[str]] = None,
    ) -> List[DetectionResult]:
        """
        Analyze multiple pieces of content.
        
        Args:
            contents: List of content items
            modalities: List of modalities to analyze
            
        Returns:
            List of DetectionResults
        """
        return [self.analyze(content, modalities) for content in contents]

    def analyze_text(self, text: str) -> DetectionResult:
        """Analyze text for fake news indicators."""
        return self.analyze({'text': text}, modalities=['text'])

    def analyze_image(self, image_path: str) -> DetectionResult:
        """Analyze image for fake/manipulated content indicators."""
        return self.analyze({'image': image_path}, modalities=['image'])

    def analyze_video(self, video_path: str) -> DetectionResult:
        """Analyze video for fake content indicators."""
        return self.analyze({'video': video_path}, modalities=['video'])

    def analyze_audio(self, audio_path: str) -> DetectionResult:
        """Analyze audio for misleading speech/deepfake indicators."""
        return self.analyze({'audio': audio_path}, modalities=['audio'])

    @staticmethod
    def _format_result(engine_result: Dict[str, Any]) -> DetectionResult:
        """Convert engine result to DetectionResult"""
        confidence = engine_result.get('confidence_score', 0.5)
        is_fake = confidence > 0.5

        # Determine risk level
        if confidence > 0.9:
            risk_level = 'critical'
        elif confidence > 0.75:
            risk_level = 'high'
        elif confidence > 0.6:
            risk_level = 'medium'
        else:
            risk_level = 'low'

        return DetectionResult(
            is_fake=is_fake,
            confidence=confidence,
            score=engine_result.get('trust_score', 0.5),
            risk_level=risk_level,
            risk_factors=engine_result.get('risk_factors', []),
            credibility_indicators=engine_result.get('credibility_indicators', {}),
            explanation=engine_result.get('explanation', 'No explanation available'),
            metadata=engine_result.get('metadata', {}),
        )

    @staticmethod
    def _error_result(error_msg: str) -> DetectionResult:
        """Create error result"""
        return DetectionResult(
            is_fake=False,
            confidence=0.0,
            score=0.0,
            risk_level='low',
            risk_factors=[],
            credibility_indicators={},
            explanation=f"Error during analysis: {error_msg}",
            metadata={'error': error_msg},
        )


class PsyopsDetector:
    """
    Detector for identifying psychological operations (psyops) and manipulation tactics.
    
    Detects:
    - Emotional manipulation
    - Propaganda techniques
    - Coordinated narratives
    - Influence operations
    - Extremist rhetoric
    
    Example:
        >>> detector = PsyopsDetector()
        >>> result = detector.analyze("URGENT: You MUST share this immediately...")
        >>> print(f"Is Psyops: {result.is_psyops}")
        >>> print(f"Manipulation Score: {result.manipulation_score:.2%}")
    """

    def __init__(self, model_path: Optional[str] = None):
        """
        Initialize the Psyops Detector.
        
        Args:
            model_path: Path to pre-trained model (optional)
        """
        self.engine = TrustEngine({
            'model_path': model_path,
            'detection_type': 'psyops'
        })
        logger.info("PsyopsDetector initialized")

    def analyze(
        self,
        content: Union[str, Dict[str, Any]],
        modalities: Optional[List[str]] = None,
    ) -> 'PsyopsResult':
        """
        Analyze content for psyops/manipulation indicators.
        
        Args:
            content: Text content or dict with media
            modalities: List of modalities to analyze
            
        Returns:
            PsyopsResult with analysis
        """
        if isinstance(content, str):
            content = {'text': content}

        if modalities is None:
            modalities = ['text']
            if 'image' in content:
                modalities.append('image')

        try:
            result = self.engine.analyze_content(content, modalities)
            return self._format_result(result)
        except Exception as e:
            logger.error(f"Analysis error: {e}")
            return self._error_result(str(e))

    def analyze_text(self, text: str) -> 'PsyopsResult':
        """Analyze text for propaganda and manipulation tactics."""
        return self.analyze({'text': text}, modalities=['text'])

    def detect_propaganda_techniques(self, text: str) -> Dict[str, float]:
        """
        Detect specific propaganda techniques.
        
        Returns scores for: loaded language, bandwagon, false dilemma,
        appeal to authority, emotional appeal, etc.
        """
        result = self.analyze_text(text)
        return result.propaganda_scores

    def detect_emotional_manipulation(self, text: str) -> float:
        """Detect emotional manipulation tactics. Returns score 0-1."""
        result = self.analyze_text(text)
        return result.manipulation_score

    @staticmethod
    def _format_result(engine_result: Dict[str, Any]) -> 'PsyopsResult':
        """Convert engine result to PsyopsResult"""
        manipulation_score = engine_result.get('manipulation_score', 0.0)

        return PsyopsResult(
            is_psyops=manipulation_score > 0.5,
            manipulation_score=manipulation_score,
            propaganda_scores=engine_result.get('propaganda_techniques', {}),
            detected_tactics=engine_result.get('detected_tactics', []),
            emotional_appeal_score=engine_result.get('emotional_score', 0.0),
            urgency_markers=engine_result.get('urgency_markers', []),
            explanation=engine_result.get('explanation', 'No explanation available'),
            confidence=engine_result.get('confidence', 0.0),
            metadata=engine_result.get('metadata', {}),
        )

    @staticmethod
    def _error_result(error_msg: str) -> 'PsyopsResult':
        """Create error result"""
        return PsyopsResult(
            is_psyops=False,
            manipulation_score=0.0,
            propaganda_scores={},
            detected_tactics=[],
            emotional_appeal_score=0.0,
            urgency_markers=[],
            explanation=f"Error during analysis: {error_msg}",
            confidence=0.0,
            metadata={'error': error_msg},
        )


@dataclass
class PsyopsResult:
    """Result of a psyops analysis"""
    is_psyops: bool
    manipulation_score: float  # 0-1
    propaganda_scores: Dict[str, float]
    detected_tactics: List[str]
    emotional_appeal_score: float
    urgency_markers: List[str]
    explanation: str
    confidence: float
    metadata: Dict[str, Any]

    def to_dict(self) -> Dict[str, Any]:
        """Convert result to dictionary"""
        return asdict(self)

    def __str__(self) -> str:
        return f"PsyopsResult(is_psyops={self.is_psyops}, manipulation={self.manipulation_score:.2%})"


class TrustAnalyzer:
    """
    General-purpose trust analyzer for credibility assessment.
    
    Can analyze:
    - Source credibility
    - Content credibility
    - Author reliability
    - Overall trust score
    """

    def __init__(self):
        """Initialize Trust Analyzer"""
        self.engine = TrustEngine({'detection_type': 'general'})
        self.fake_news_detector = FakeNewsDetector()
        self.psyops_detector = PsyopsDetector()
        logger.info("TrustAnalyzer initialized")

    def analyze_comprehensive(
        self,
        content: Union[str, Dict[str, Any]],
        modalities: Optional[List[str]] = None,
    ) -> 'ComprehensiveAnalysis':
        """
        Perform comprehensive trust analysis.
        
        Returns analysis for fake news, psyops, credibility, etc.
        """
        if isinstance(content, str):
            content = {'text': content}

        fake_news_result = self.fake_news_detector.analyze(content, modalities)
        psyops_result = self.psyops_detector.analyze(content, modalities)
        general_result = self.engine.analyze_content(content, modalities)

        return ComprehensiveAnalysis(
            fake_news_analysis=fake_news_result,
            psyops_analysis=psyops_result,
            general_credibility=general_result.get('trust_score', 0.5),
            source_credibility=general_result.get('source_credibility', 0.5),
            overall_risk_level=self._determine_overall_risk(fake_news_result, psyops_result),
            recommendations=self._generate_recommendations(
                fake_news_result, psyops_result, general_result
            ),
        )

    @staticmethod
    def _determine_overall_risk(
        fake_news_result: DetectionResult,
        psyops_result: PsyopsResult,
    ) -> str:
        """Determine overall risk level"""
        max_confidence = max(
            fake_news_result.confidence,
            psyops_result.manipulation_score
        )

        if max_confidence > 0.8:
            return 'critical'
        elif max_confidence > 0.6:
            return 'high'
        elif max_confidence > 0.4:
            return 'medium'
        else:
            return 'low'

    @staticmethod
    def _generate_recommendations(
        fake_news_result: DetectionResult,
        psyops_result: PsyopsResult,
        general_result: Dict[str, Any],
    ) -> List[str]:
        """Generate recommendations based on analysis"""
        recommendations = []

        if fake_news_result.is_fake:
            recommendations.append("This content shows signs of misinformation. Verify before sharing.")

        if psyops_result.is_psyops:
            recommendations.append("This content uses manipulation tactics. Be cautious about emotional reactions.")

        if psyops_result.urgency_markers:
            recommendations.append("This content uses artificial urgency. Take time to verify facts.")

        if not recommendations:
            recommendations.append("Content appears credible, but always verify important claims.")

        return recommendations


@dataclass
class ComprehensiveAnalysis:
    """Result of comprehensive trust analysis"""
    fake_news_analysis: DetectionResult
    psyops_analysis: PsyopsResult
    general_credibility: float
    source_credibility: float
    overall_risk_level: str
    recommendations: List[str]

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            'fake_news': self.fake_news_analysis.to_dict(),
            'psyops': self.psyops_analysis.to_dict(),
            'general_credibility': self.general_credibility,
            'source_credibility': self.source_credibility,
            'overall_risk_level': self.overall_risk_level,
            'recommendations': self.recommendations,
        }

    def __str__(self) -> str:
        return f"Analysis(risk={self.overall_risk_level}, fake_news={self.fake_news_analysis.is_fake}, psyops={self.psyops_analysis.is_psyops})"
