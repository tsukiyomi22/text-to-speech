import os
import speech_recognition as sr
from pydub import AudioSegment
from pydub.playback import play
import threading
from datetime import datetime

class TextToSpeech:
    """
    A class to convert text to speech.

    Attributes:
        language (str): The language of the speech.
        speaker_id (int): The ID of the speaker.
    """

    def __init__(self, language: str = 'en-US', speaker_id: int = 0):
        self.language = language
        self.speaker_id = speaker_id

    def _get_audio(self, text: str) -> sr.AudioData:
        """
        Get the audio data from the given text.

        Args:
            text (str): The text to convert to speech.

        Returns:
            sr.AudioData: The audio data.
        """
        r = sr.Recognizer()
        with sr.Microphone() as source:
            audio = r.listen(source)
            try:
                return r.recognize_google(audio, language=self.language)
            except sr.UnknownValueError:
                raise Exception("Speech recognition could not understand the audio")
            except sr.RequestError as e:
                print(f"Request error: {e}")
        raise Exception("Failed to get speech")

    def _save_audio(self, audio_data: str) -> None:
        """
        Save the given audio data to a file.

        Args:
            audio_data (str): The audio data.
        """
        # Convert the audio data to bytes
        audio_bytes = audio_data.encode('utf-8')

        # Create an AudioSegment object from the bytes
        audio_segment = AudioSegment.from_mp3(audio_bytes)

        # Save the AudioSegment object to a file
        filename, extension = os.path.splitext(os.getcwd() + '/output.mp3')
        audio_segment.export(filename + extension, format='mp3')

    def convert(self, text: str) -> None:
        """
        Convert the given text to speech.

        Args:
            text (str): The text to convert to speech.
        """
        try:
            # Get the audio data from the given text
            audio_data = self._get_audio(text)

            # Save the audio data to a file
            threading.Thread(target=self._save_audio, args=(audio_data,)).start()

            print(f"Text to Speech conversion started at {datetime.now()}")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    # Create an instance of the TextToSpeech class
    tts = TextToSpeech()

    # Convert some text to speech
    tts.convert("Hello, world!")