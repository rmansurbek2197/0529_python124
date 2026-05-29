class SubtitleSynchronizer:
    def __init__(self, subtitle_file, video_file):
        self.subtitle_file = subtitle_file
        self.video_file = video_file
        self.subtitle_data = self.load_subtitle_data()
        self.video_data = self.load_video_data()

    def load_subtitle_data(self):
        with open(self.subtitle_file, 'r') as f:
            lines = f.readlines()
            subtitle_data = []
            for line in lines:
                parts = line.strip().split(',')
                if len(parts) == 3:
                    start_time, end_time, text = parts
                    subtitle_data.append({'start_time': start_time, 'end_time': end_time, 'text': text})
            return subtitle_data

    def load_video_data(self):
        with open(self.video_file, 'r') as f:
            lines = f.readlines()
            video_data = []
            for line in lines:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    time, frame = parts
                    video_data.append({'time': time, 'frame': frame})
            return video_data

    def synchronize(self):
        synchronized_data = []
        for subtitle in self.subtitle_data:
            for video in self.video_data:
                if subtitle['start_time'] <= video['time'] <= subtitle['end_time']:
                    synchronized_data.append({'time': video['time'], 'frame': video['frame'], 'text': subtitle['text']})
        return synchronized_data

    def save_synchronized_data(self, synchronized_data, output_file):
        with open(output_file, 'w') as f:
            for data in synchronized_data:
                f.write(f"{data['time']},{data['frame']},{data['text']}\n")

def main():
    subtitle_file = 'subtitle.txt'
    video_file = 'video.txt'
    output_file = 'synchronized.txt'
    synchronizer = SubtitleSynchronizer(subtitle_file, video_file)
    synchronized_data = synchronizer.synchronize()
    synchronizer.save_synchronized_data(synchronized_data, output_file)

main()