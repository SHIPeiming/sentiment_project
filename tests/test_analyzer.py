import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.sentiment_analyzer import analyze_sentiment

def test_positive_sentiment():
    assert analyze_sentiment("Textblob is great!") == "Positive"

def test_negative_sentiment():
    assert analyze_sentiment("This is awful.") == "Negative"

def test_neutral_sentiment():
    assert analyze_sentiment("This is a pen.") == "Neutral"
