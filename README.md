**Text to Speech (MP3) Converter**
=====================================

Convert written text to MP3 audio files.

### Features

* Supports multiple voices and languages
* High-quality audio output
* Fast conversion speed
* Compatible with various platforms (Windows, macOS, Linux)

### Installation

```bash
pip install -r requirements.txt
```

### Usage Examples

**Basic Usage**

```python
import tts

text = "Hello, World!"
output_file = "hello.mp3"
tts.convert(text, output_file)
```

**Customizing Settings**

```python
import tts

text = "This is a sample text."
voice_id = "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0"
output_file = "sample.mp3"

tts.convert(text, voice_id, output_file)
```

### Supported Languages

* English (US)
* Spanish
* French
* German
* Italian
* Portuguese

For more information on supported languages and voices, refer to the [TTS library documentation](https://github.com/microsoft/Windows-Text-to-Speech).

Note: This project uses the Microsoft Azure Text-to-Speech API. For commercial use, please contact Microsoft for licensing information.