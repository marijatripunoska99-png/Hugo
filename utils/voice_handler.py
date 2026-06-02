#!/usr/bin/env python3
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class VoiceHandler:
    def __init__(self):
        self.sr_available = False
        self.tts_available = False
        self.sr = None
        self.engine = None
        self._initialize()
    
    def _initialize(self):
        try:
            import speech_recognition
            self.sr = speech_recognition.Recognizer()
            self.sr_available = True
            logger.info("✅ Speech recognition available")
        except ImportError:
            logger.warning("⚠️ Speech recognition not available")
        try:
            import pyttsx3
            self.engine = pyttsx3.init()
            self.tts_available = True
            logger.info("✅ Text-to-speech available")
        except ImportError:
            logger.warning("⚠️ TTS not available")
    
    def is_available(self) -> bool:
        return self.sr_available and self.tts_available
    
    def listen(self, language: str = 'mk', timeout: int = 10) -> Optional[str]:
        if not self.sr_available or not self.sr:
            return None
        try:
            with self.sr.Microphone() as source:
                print("🎤 Listening...")
                audio = self.sr.listen(source, timeout=timeout)
            text = self.sr.recognize_google(audio, language=self._get_lang_code(language))
            return text
        except Exception as e:
            logger.error(f"Voice error: {e}")
            return None
    
    def speak(self, text: str, language: str = 'mk'):
        if not self.tts_available or not self.engine:
            return
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            logger.error(f"TTS error: {e}")
    
    @staticmethod
    def _get_lang_code(language: str) -> str:
        codes = {'mk': 'mk-MK', 'en': 'en-US'}
        return codes.get(language, 'en-US')