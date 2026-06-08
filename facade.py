class VideoFile:
    def __init__(self, filename: str):
        self.filename = filename
    
    def get_filename(self):
        return self.filename

class Codec:
    pass

class OggCompressionCodec(Codec):
    def __init__(self):
        self.type = "ogg"

class MPEG4CompressionCodec(Codec):
    def __init__(self):
        self.type = "mp4"

class VideoConverter:
    def convert(self, filename: str, format: str):
        return f"VideoConverter: Конвертирован {filename} в формат {format}"

class AudioMixer:
    def fix_audio(self, video_file: VideoFile):
        return f"AudioMixer: Аудио для {video_file.get_filename()} настроено"

class BitrateReader:
    @staticmethod
    def read(filename: str):
        return f"BitrateReader: Прочитан файл {filename}"
    
    @staticmethod
    def convert(data: str, codec: Codec):
        return f"BitrateReader: Конвертированы данные с кодеком {codec.type}"

class VideoConversionFacade:
    def __init__(self):
        self._converter = VideoConverter()
        self._audio_mixer = AudioMixer()
        self._bitrate_reader = BitrateReader()
    
    def convert_video(self, filename: str, format: str):
        results = []
        results.append("VideoConversionFacade: Начинаю конвертацию видео...\n")
        video_file = VideoFile(filename)
        results.append(f"Создан объект: {video_file.get_filename()}")
        read_data = self._bitrate_reader.read(filename)
        results.append(f"{read_data}")

        if format == "mp4":
            codec = MPEG4CompressionCodec()
        else:
            codec = OggCompressionCodec()

        results.append(f"Выбран кодек: {codec.type}")
        converted = self._bitrate_reader.convert(read_data, codec)
        results.append(f"{converted}")
        audio_fixed = self._audio_mixer.fix_audio(video_file)
        results.append(f"{audio_fixed}")
        final_result = self._converter.convert(filename, format)
        results.append(f"{final_result}")
        results.append("\nVideoConversionFacade: Конвертация завершена успешно!")
        return "\n".join(results)


def client_code(facade: VideoConversionFacade):
    result = facade.convert_video("my_video.avi", "mp4")
    print(result)

def main():
    facade = VideoConversionFacade()
    client_code(facade)

if __name__ == "__main__":
    main()
