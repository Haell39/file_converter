def convert_audio(
    input_path: str,
    output_path: str,
    input_format: str,
    target_format: str,
) -> None:
    try:
        from pydub import AudioSegment
    except ImportError:
        raise ImportError(
            "pydub is required for audio conversion.\n"
            "Install it with: pip install pydub\n"
            "FFmpeg must also be installed and available on your PATH."
        )

    audio = AudioSegment.from_file(input_path, format=input_format)

    export_kwargs: dict = {}
    if target_format == "mp3":
        export_kwargs["bitrate"] = "192k"

    audio.export(output_path, format=target_format, **export_kwargs)
