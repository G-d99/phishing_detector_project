# backend/detector.py
from models import DetectionResponse

def detect_threat(input_text: str) -> DetectionResponse:
    reasoning = []
    risk_score = 0
    final_judgement = "정상"  # 기본값
    threat_type = None
    phishing_subtype = None
    recommended_action = "None"

    if "paypa1" in input_text:
        reasoning.append("URL 변조, 문자 치환(paypa1 등)")
        risk_score += 50
        final_judgement = "악성"
        threat_type = "피싱"
        phishing_subtype = "크리덴셜 하베스팅"
        recommended_action = "신고, 계정 비밀번호 변경, MFA 재등록, URL 차단"

    # 추가: 정상 URL 판단 근거 예시
    if input_text.startswith("https://") or input_text.startswith("http://"):
        reasoning.append("정상 URL 형식 확인")
        risk_score = max(risk_score, 0)
        final_judgement = "정상"
        recommended_action = "없음"

    return DetectionResponse(
        final_judgement=final_judgement,
        threat_type=threat_type,
        phishing_subtype=phishing_subtype,
        reasoning=reasoning,
        risk_score=risk_score,
        recommended_action=recommended_action
    )
from models import DetectionResponse

def detect_threat(input_text: str) -> DetectionResponse:
    reasoning = []
    risk_score = 0
    final_judgement = "정상"
    threat_type = None
    phishing_subtype = None
    recommended_action = "None"

    text = str(input_text).lower()

    # URL 변조 예시
    if "paypa1" in text:
        reasoning.append("URL 변조, 문자 치환(paypa1)")
        risk_score += 50
        final_judgement = "악성"
        threat_type = "피싱"
        phishing_subtype = "크리덴셜 하베스팅(로그인 정보 탈취)"
        recommended_action = "신고, 계정 비밀번호 변경, MFA 재등록, URL 차단"

    # HTTPS 미사용
    if text.startswith("http://"):
        reasoning.append("HTTPS 미사용")
        risk_score += 10
        if risk_score >= 61:
            final_judgement = "악성"
        elif risk_score >= 31:
            final_judgement = "의심"

    return DetectionResponse(
        final_judgement=final_judgement,
        threat_type=threat_type,
        phishing_subtype=phishing_subtype,
        reasoning=reasoning,
        risk_score=risk_score,
        recommended_action=recommended_action
    )
