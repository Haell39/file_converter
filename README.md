# FileConvert

A minimalist file converter that runs locally in your browser.  
No uploads to external servers — everything stays on your machine.

## Supported formats

| Category  | Conversions |
|-----------|-------------|
| Images    | PNG · JPG · WebP · BMP · GIF · TIFF |
| Documents | PDF → TXT · DOCX → TXT · TXT → PDF · MD → HTML / TXT |
| Audio     | MP3 · WAV · OGG · FLAC |
| Data      | CSV · JSON · XML · YAML · XLSX |

## Requirements

- Python 3.10+
- [FFmpeg](https://ffmpeg.org/download.html) on PATH *(audio conversions only)*

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

Open [http://localhost:5000](http://localhost:5000).

## License

[MIT](LICENSE)
