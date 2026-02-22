import os
import librosa
import librosa.display
import matplotlib.pyplot as plt

# 현재 실행 중인 MFCC.py 파일의 폴더 경로를 가져옵니다.
current_dir = os.path.dirname(os.path.abspath(__file__))

# 폴더 경로와 파일 이름을 결합하여 전체 경로를 만듭니다.
file_path = os.path.join(current_dir, 'sample_STT.wav')

# 파일이 실제로 존재하는지 확인 (디버깅용)
if not os.path.exists(file_path):
    print(f"파일을 찾을 수 없습니다: {file_path}")
else:
    sig, sr = librosa.load(file_path, sr=22050)

# 2. MFCC 추출
# n_mfcc=20: 20개의 특징점 추출 (숫자가 클수록 상세함)
mfccs = librosa.feature.mfcc(y=sig, sr=sr, n_mfcc=20)

# 3. 시각화 (벨로그 기록용 이미지 생성)
plt.figure(figsize=(10, 4))
librosa.display.specshow(mfccs, x_axis='time')
plt.colorbar()
plt.title('MFCC of AACommu Sample')
plt.tight_layout()
plt.show()