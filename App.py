import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input
from tensorflow.keras import layers, models
from tensorflow.keras.layers import Input
import cv2
import os
from dotenv import load_dotenv
from groq import Groq
from deep_translator import GoogleTranslator
from gtts import gTTS


# =====================================================
# TRANSLATION DICTIONARY
# =====================================================

translations = {

    "en": {
        "title": "Plant Disease Detection",
        "desc": "Upload a leaf image to identify the disease and get expert care advice.",
        "upload": "Choose a leaf image...",
        "prediction": "Prediction",
        "confidence": "Confidence",
        "severity_label": "Estimated Severity",
        "high": "High",
        "moderate": "Moderate",
        "low": "Low (Early Stage)",
        "orig": "Original",
        "cam": "Grad-CAM Focus",
        "advice_header": "Actionable Care Advice:",
        "download_btn": "📥 Download Diagnosis Report",
        "spinner": "Consulting AI agricultural expert...",
        "voice_btn": "🔊 Read Advice Aloud",
        "farming_method": "Care Method"
    },

    "hi": {
        "title": "पादप रोग का पता लगाना",
        "desc": "रोग की पहचान करने और विशेषज्ञ सलाह प्राप्त करने के लिए पत्ती की छवि अपलोड करें।",
        "upload": "पत्ती की छवि चुनें...",
        "prediction": "पूर्वानुमान",
        "confidence": "आत्मविश्वास",
        "severity_label": "अनुमानित गंभीरता",
        "high": "उच्च",
        "moderate": "मध्यम",
        "low": "कम (प्रारंभिक चरण)",
        "orig": "मूल",
        "cam": "Grad-CAM फोकस",
        "advice_header": "कार्यात्मक देखभाल सलाह:",
        "download_btn": "📥 निदान रिपोर्ट डाउनलोड करें",
        "spinner": "एआई कृषि विशेषज्ञ से सलाह ली जा रही है...",
        "voice_btn": "🔊 सलाह सुनें",
        "farming_method": "देखभाल का तरीका"
    },

    "te": {
        "title": "మొక్కల వ్యాధి గుర్తింపు",
        "desc": "వ్యాధిని గుర్తించడానికి మరియు నిపుణుల సలహాలను పొందడానికి ఆకు చిత్రాన్ని అప్‌లోడ్ చేయండి.",
        "upload": "ఆకు చిత్రాన్ని ఎంచుకోండి...",
        "prediction": "అంచనా (Prediction)",
        "confidence": "నమ్మకం",
        "severity_label": "అంచనా వేయబడిన తీవ్రత",
        "high": "అధిక (High)",
        "moderate": "మధ్యస్థం",
        "low": "తక్కువ (ప్రారంభ దశ)",
        "orig": "అసలైన",
        "cam": "Grad-CAM ఫోకస్",
        "advice_header": "చర్య తీసుకోదగిన సంరక్షణ సలహా:",
        "download_btn": "📥 రోగనిర్ధారణ నివేదికను డౌన్‌లోడ్ చేయండి",
        "spinner": "AI వ్యవసాయ నిపుణుల సలహాను పొందుతున్నాము...",
        "voice_btn": "🔊 సలహాను వినండి",
        "farming_method": "సంరక్షణ పద్ధతి"
    }
}


# =====================================================
# TEXT TO SPEECH
# =====================================================

def text_to_speech(text, lang_code):

    tts = gTTS(
        text=text,
        lang=lang_code
    )

    tts.save("response.mp3")

    return "response.mp3"
