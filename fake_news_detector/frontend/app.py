"""
Fake News Detection Chatbot Frontend
Streamlit application for interactive news classification.

Run with: streamlit run frontend/app.py
"""

import streamlit as st
import requests
import os
from typing import Optional

# Configuration
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

# Page configuration
st.set_page_config(
    page_title="Fake News Detector",
    page_icon="🔍",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        text-align: center;
        color: #1E88E5;
        padding: 20px 0;
    }
    .result-box {
        padding: 20px;
        border-radius: 10px;
        margin: 20px 0;
    }
    .fake-news {
        background-color: #ffebee;
        border-left: 5px solid #f44336;
    }
    .real-news {
        background-color: #e8f5e9;
        border-left: 5px solid #4caf50;
    }
    .unsure-news {
        background-color: #fff3e0;
        border-left: 5px solid #ff9800;
    }
    .confidence-bar {
        height: 20px;
        border-radius: 10px;
        background-color: #e0e0e0;
        overflow: hidden;
    }
    </style>
""", unsafe_allow_html=True)


def call_classification_api(text: str) -> Optional[dict]:
    """
    Call the backend API to classify news text.
    
    Args:
        text: News text to classify
        
    Returns:
        dict with classification results or None if error
    """
    try:
        response = requests.post(
            f"{BACKEND_URL}/classify",
            json={"text": text},
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend API. Please ensure the backend is running on http://localhost:8000")
        return None
    except requests.exceptions.Timeout:
        st.error("⏱️ Request timed out. Please try again.")
        return None
    except requests.exceptions.HTTPError as e:
        st.error(f"❌ API Error: {e.response.json().get('detail', 'Unknown error')}")
        return None
    except Exception as e:
        st.error(f"❌ Unexpected error: {str(e)}")
        return None


def display_result(result: dict):
    """
    Display the classification result in a nicely formatted way.
    
    Args:
        result: Classification result dict with label, confidence, rationale
    """
    label = result['label']
    confidence = result['confidence']
    rationale = result['rationale']
    
    # Determine styling based on label
    if label == "Fake":
        box_class = "fake-news"
        emoji = "❌"
        color = "#f44336"
    elif label == "Real":
        box_class = "real-news"
        emoji = "✅"
        color = "#4caf50"
    else:  # Unsure
        box_class = "unsure-news"
        emoji = "⚠️"
        color = "#ff9800"
    
    # Display result box
    st.markdown(f'<div class="result-box {box_class}">', unsafe_allow_html=True)
    
    # Label with emoji
    st.markdown(f"## {emoji} Classification: **{label}**")
    
    # Confidence score
    st.markdown(f"**Confidence:** {confidence:.1%}")
    
    # Visual confidence bar
    st.progress(confidence)
    
    # Rationale
    st.markdown("**Reasoning:**")
    st.write(rationale)
    
    st.markdown('</div>', unsafe_allow_html=True)


def main():
    """Main Streamlit application"""
    
    # Header
    st.markdown('<h1 class="main-header">🔍 Fake News Detection Chatbot</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.write("""
        This chatbot uses AI to analyze news headlines and articles to determine 
        if they are likely **Fake**, **Real**, or **Unsure**.
        """)
        
        st.header("📝 How to Use")
        st.write("""
        1. Enter a news headline or article text
        2. Click the "Analyze News" button
        3. Review the classification, confidence score, and reasoning
        """)
        
        st.header("⚠️ Disclaimer")
        st.warning("""
        This tool provides AI-based analysis and should not be considered 
        definitive fact-checking. Always verify important information through 
        multiple reliable sources.
        """)
        
        st.header("🔧 Backend Status")
        try:
            health_response = requests.get(f"{BACKEND_URL}/health", timeout=5)
            if health_response.status_code == 200:
                st.success("✅ Backend connected")
            else:
                st.error("❌ Backend error")
        except:
            st.error("❌ Backend offline")
    
    # Main content area
    st.subheader("Enter News Text to Analyze")
    
    # Text input area
    news_text = st.text_area(
        label="Paste a news headline, paragraph, or article:",
        placeholder="Example: 'Scientists discover that chocolate cures all diseases overnight...'",
        height=150,
        help="Enter at least 10 characters for analysis"
    )
    
    # Example buttons
    st.markdown("**Quick Examples:**")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📰 Real News Example"):
            news_text = "NASA successfully launches James Webb Space Telescope to study the early universe and distant galaxies."
            st.session_state.example_text = news_text
    
    with col2:
        if st.button("🚨 Fake News Example"):
            news_text = "Scientists prove that 5G towers cause coronavirus and turn people into zombies overnight."
            st.session_state.example_text = news_text
    
    with col3:
        if st.button("❓ Unsure Example"):
            news_text = "Local politician promises to fix all problems if elected."
            st.session_state.example_text = news_text
    
    # Update text area with example if button was clicked
    if 'example_text' in st.session_state:
        news_text = st.session_state.example_text
        del st.session_state.example_text
        st.rerun()
    
    # Analyze button
    st.markdown("---")
    analyze_button = st.button("🔍 Analyze News", type="primary", use_container_width=True)
    
    # Process classification
    if analyze_button:
        if not news_text or len(news_text.strip()) < 10:
            st.warning("⚠️ Please enter at least 10 characters of text to analyze.")
        else:
            with st.spinner("🤔 Analyzing news text with AI..."):
                result = call_classification_api(news_text.strip())
                
                if result:
                    st.success("✨ Analysis complete!")
                    display_result(result)
                    
                    # Option to analyze another
                    st.markdown("---")
                    if st.button("🔄 Analyze Another"):
                        st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "Powered by OpenAI GPT | Built with FastAPI & Streamlit"
        "</div>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
