"""
Example: Running Trust Sense as an API Server
==============================================

This example shows how to:
1. Start the REST API server
2. Make requests to the API
3. Handle responses

Requirements:
  pip install trust-sense[api]
  pip install requests  # For client examples
"""

# Example 1: Start the API Server
def start_api_server():
    """Start the Trust Sense API server"""
    print("""
    Example: Starting the API Server
    ================================
    
    Code:
        from trust_sense import TrustAPI
        
        api = TrustAPI(
            host='0.0.0.0',
            port=8000,
            debug=True
        )
        api.run()
    
    Then open: http://localhost:8000/docs
    """)


# Example 2: API Client Usage
def api_client_example():
    """Example of using the API as a client"""
    print("""
    Example: API Client
    ===================
    
    Code:
        import requests
        
        # Analyze for fake news
        response = requests.post(
            'http://localhost:8000/analyze/fake-news',
            json={
                'text': 'Breaking news: Scientists discover cure for common cold!'
            }
        )
        
        result = response.json()
        print(f"Is Fake: {result['is_fake']}")
        print(f"Confidence: {result['confidence']:.2%}")
        
        # Analyze for psyops
        response = requests.post(
            'http://localhost:8000/analyze/psyops',
            json={
                'text': 'URGENT: SHARE THIS OR YOU\'LL REGRET IT!!!'
            }
        )
        
        result = response.json()
        print(f"Manipulation Score: {result['manipulation_score']:.2%}")
    """)


# Example 3: Batch Processing
def batch_processing_example():
    """Example of batch processing through API"""
    print("""
    Example: Batch Processing
    ==========================
    
    Code:
        import requests
        
        texts = [
            'Article 1...',
            'Article 2...',
            'Article 3...',
        ]
        
        for text in texts:
            response = requests.post(
                'http://localhost:8000/analyze/trust',
                json={'text': text}
            )
            result = response.json()
            print(f"Risk Level: {result['risk_level']}")
    """)


# Example 4: Docker Deployment
def docker_deployment_example():
    """Example of deploying with Docker"""
    print("""
    Example: Docker Deployment
    ===========================
    
    1. Create a server script (server.py):
        
        from trust_sense import TrustAPI
        
        api = TrustAPI(
            host='0.0.0.0',
            port=8000
        )
        
        if __name__ == '__main__':
            api.run()
    
    
    2. Build and run:
        
        docker build -t trust-sense:latest .
        docker run -p 8000:8000 trust-sense:latest
    """)


# Example 5: Kubernetes Deployment
def kubernetes_example():
    """Example of Kubernetes deployment"""
    print("""
    Example: Kubernetes Deployment
    ===============================
    
    Create deployment.yaml:
        
        apiVersion: apps/v1
        kind: Deployment
        metadata:
          name: trust-sense-api
        spec:
          replicas: 3
          selector:
            matchLabels:
              app: trust-sense
          template:
            metadata:
              labels:
                app: trust-sense
            spec:
              containers:
              - name: api
                image: trust-sense:latest
                ports:
                - containerPort: 8000
                resources:
                  requests:
                    memory: "2Gi"
                    cpu: "1"
    
    Deploy:
        kubectl apply -f deployment.yaml
    """)


# Example 6: Production Configuration
def production_config_example():
    """Example of production configuration"""
    print("""
    Example: Production Configuration
    ==================================
    
    Code:
        from trust_sense import TrustAPI
        import logging
        
        # Setup logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        api = TrustAPI(
            host='0.0.0.0',
            port=8000,
            debug=False,
            workers=4,
            max_content_length=10 * 1024 * 1024,  # 10MB limit
            timeout=30,
        )
        
        api.run()
    """)


# Example 7: Adding Custom Endpoints
def custom_endpoints_example():
    """Example of adding custom endpoints"""
    print("""
    Example: Custom Endpoints
    ==========================
    
    Code:
        from trust_sense import TrustAPI
        from fastapi import FastAPI
        
        api = TrustAPI()
        app = api.app  # Get underlying FastAPI app
        
        @app.post('/custom/analyze')
        async def custom_analyze(data: dict):
            # Custom analysis logic
            result = api.engine.analyze(data['text'])
            return {
                'custom_field': 'value',
                'result': result
            }
        
        api.run()
    """)


if __name__ == '__main__':
    print("Trust Sense API Examples\n")
    
    start_api_server()
    api_client_example()
    batch_processing_example()
    docker_deployment_example()
    kubernetes_example()
    production_config_example()
    custom_endpoints_example()
    
    print("\nFor more examples, visit:")
    print("  https://github.com/trust-sense/trust-sense/tree/main/examples")
