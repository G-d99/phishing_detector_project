# backend/models.py
from pydantic import BaseModel
from typing import Optional

class DetectionRequest(BaseModel):
    input_text: str  # URL, HTML, 이메일 본문 등

class DetectionResponse(BaseModel):
    final_judgement: str            # 정상 / 악성 / 의심
    threat_type: Optional[str]      # 피싱 / 멀웨어 / 랜섬웨어
    phishing_subtype: Optional[str] # 피싱 세부 유형
    reasoning: list[str]            # 판단 근거 (C 방식)
    risk_score: int                 # 0~100
    recommended_action: str

from pydantic import BaseModel
from typing import Optional, List

class DetectionRequest(BaseModel):
    input_text: Optional[str] = None   # URL, 이메일 본문, 메시지
    input_file: Optional[bytes] = None # 업로드 파일 (HTML, 이메일 등)

class DetectionResponse(BaseModel):
    final_judgement: str             # 정상 / 악성 / 의심
    threat_type: Optional[str]       # 피싱 / 멀웨어 / 랜섬웨어
    phishing_subtype: Optional[str]  # 피싱 세부 유형
    reasoning: List[str]             # 판단 근거 (C 방식)
    risk_score: int                  # 0~100
    recommended_action: str

