"""APTE 노트북의 데이터 경로. 기존 작업 폴더와 단독 복제한 저장소를 모두 지원한다."""
from pathlib import Path

REPOSITORY = Path(__file__).resolve().parent
external_data = REPOSITORY.parent / "데이터"
internal_data = REPOSITORY / "데이터"
DATA_ROOT = internal_data if internal_data.is_dir() and not (external_data / "01_원자료").is_dir() else external_data
RAW_CRASH = DATA_ROOT / "01_원자료" / "사고"
RAW_VDS = DATA_ROOT / "01_원자료" / "VDS"
REFERENCE = DATA_ROOT / "02_기준자료"
COMMON_VDS = DATA_ROOT / "03_중간자료" / "공통" / "VDS"
COMMON_CRASH = DATA_ROOT / "03_중간자료" / "공통" / "사고"
SHARED_SEGMENTS = DATA_ROOT / "03_중간자료" / "공통" / "구간시간"
ARCHIVES = DATA_ROOT / "05_보관본" / "연도별 전처리"
RISK_NOTEBOOKS = REPOSITORY / "노트북" / "04_사고위험·상태전이"
SENSITIVITY_NOTEBOOKS = REPOSITORY / "노트북" / "06_민감도·반복성"


class AnalysisPaths:
    def __init__(self, version):
        if version not in ("최초분석", "재분석"):
            raise ValueError(version)
        self.data = DATA_ROOT / "04_분석용" / version
        self.accidents = self.data / "사고"
        self.intermediate = DATA_ROOT / "03_중간자료" / version
        self.results = self.data / "결과"

    def segment(self, filename):
        """재생성한 분석별 파일을 우선 사용하고, 없으면 공통 구간자료를 읽는다."""
        generated = self.intermediate / filename
        return generated if generated.is_file() else SHARED_SEGMENTS / filename

    def prepare(self):
        if not DATA_ROOT.is_dir():
            raise FileNotFoundError(f"데이터 폴더를 확인하세요: {DATA_ROOT}")
        for directory in (self.accidents, self.intermediate, self.results, COMMON_VDS, COMMON_CRASH):
            directory.mkdir(parents=True, exist_ok=True)
