"""
Trust Sense - Simple Examples (No Heavy Dependencies Required)
==============================================================

These examples demonstrate basic usage without requiring torch/heavy ML deps.
"""

# Example 1: Import and Check if Package Works
def example_basic_import():
    """Simply import and use the package"""
    import trust_sense
    
    print(f"Trust Sense v{trust_sense.__version__}")
    print(f"Author: {trust_sense.__author__}")
    print(f"Available detectors: {', '.join(trust_sense.__all__[:3])}")


# Example 2: Quick Detections with Utility Functions
def example_quick_detection():
    """Use quick utility functions for fast detection"""
    from trust_sense import detect_fake_news, detect_psyops
    
    # Test texts
    suspicious_news = "Breaking: Scientists claim chocolate cures cancer!"
    manipulative_text = "SHARE THIS NOW OR THE GOVERNMENT WON'T WANT YOU TO SEE IT!!!"
    
    print("=== Quick Detection Example ===")
    print(f"News is fake? {detect_fake_news(suspicious_news)}")
    print(f"Text is psyops? {detect_psyops(manipulative_text)}")


# Example 3: Comprehensive Analysis
def example_comprehensive_analysis():
    """Use comprehensive analysis for detailed results"""
    from trust_sense import analyze_trust
    
    text = "Breaking news: New scientific breakthrough discovered!"
    
    print("=== Comprehensive Analysis ===")
    result = analyze_trust(text)
    print(result)


# Example 4: Using Detectors with Results
def example_detector_usage():
    """Use detector classes for more detailed control"""
    from trust_sense import FakeNewsDetector
    
    print("=== Detector Usage ===")
    
    # Note: This requires torch to be installed
    # Otherwise it will raise an ImportError
    try:
        detector = FakeNewsDetector()
        
        result = detector.analyze(
            "Some news article text...",
            modalities=['text']
        )
        
        print(f"Is Fake: {result.is_fake}")
        print(f"Confidence: {result.confidence:.2%}")
        print(f"Risk Level: {result.risk_level}")
        
    except ImportError as e:
        print(f"Note: Full features require installation: pip install trust-sense[full]")
        print(f"Error: {e}")


# Example 5: Custom Confidence Thresholds
def example_custom_threshold():
    """Use different confidence thresholds"""
    from trust_sense import detect_fake_news
    
    text = "Article text here..."
    
    # Strict detection (90% confidence)
    strict = detect_fake_news(text, confidence_threshold=0.9)
    
    # Lenient detection (50% confidence)
    lenient = detect_fake_news(text, confidence_threshold=0.5)
    
    print(f"Strict detection: {strict}")
    print(f"Lenient detection: {lenient}")


# Example 6: Error Handling
def example_error_handling():
    """Proper error handling for missing dependencies"""
    from trust_sense import FakeNewsDetector
    
    print("=== Error Handling Example ===")
    
    try:
        detector = FakeNewsDetector()
        result = detector.analyze("Test text")
    except ImportError as e:
        print(f"Dependencies missing: {e}")
        print("Install with: pip install trust-sense[full]")
    except Exception as e:
        print(f"Error during analysis: {e}")


# Example 7: Module Information
def example_module_info():
    """Get information about the module"""
    import trust_sense
    
    print("=== Module Information ===")
    print(f"Name: {trust_sense.__name__}")
    print(f"Version: {trust_sense.__version__}")
    print(f"Author: {trust_sense.__author__}")
    
    if hasattr(trust_sense, '_get_module_info'):
        info = trust_sense._get_module_info()
        print(f"URL: {info.get('url')}")
        print(f"Detectors: {', '.join(info.get('available_detectors', []))}")


if __name__ == "__main__":
    print("Trust Sense Examples\n")
    
    # Run basic import example
    print("1. Basic Import:")
    example_basic_import()
    
    print("\n2. Quick Detection:")
    example_quick_detection()
    
    print("\n3. Module Information:")
    example_module_info()
    
    print("\n4. Custom Thresholds:")
    example_custom_threshold()
    
    print("\n5. Comprehensive Analysis:")
    example_comprehensive_analysis()
    
    print("\nNote: For full functionality with detectors, install:")
    print("  pip install trust-sense[full]")
