import json
import random
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import FortuneRecord
from ..schemas import FortuneResponse

router = APIRouter()

FORTUNE_PROBABILITIES = [
    ("大吉", 0.15),
    ("吉", 0.20),
    ("中吉", 0.20),
    ("小吉", 0.15),
    ("末吉", 0.15),
    ("凶", 0.10),
    ("大凶", 0.05),
]

FORTUNE_POEMS = {
    "大吉": "春風得意馬蹄疾，一日看盡長安花。",
    "吉": "久旱逢甘霖，他鄉遇故知。",
    "中吉": "乘風破浪會有時，直掛雲帆濟滄海。",
    "小吉": "山重水複疑無路，柳暗花明又一村。",
    "末吉": "千淘萬漉雖辛苦，吹盡狂沙始到金。",
    "凶": "欲渡黃河冰塞川，將登太行雪滿山。",
    "大凶": "黑雲壓城城欲摧，甲光向日金鱗開。",
}

FORTUNE_DETAILS = {
    "大吉": {"願望": "必定實現", "戀愛": "天作之合", "健康": "身強體健", "失物": "即將尋回"},
    "吉": {"願望": "貴人相助", "戀愛": "進展順利", "健康": "平安無事", "失物": "耐心尋找"},
    "中吉": {"願望": "穩步向前", "戀愛": "日久生情", "健康": "注意保養", "失物": "稍有波折"},
    "小吉": {"願望": "小有所成", "戀愛": "平淡是福", "健康": "良好", "失物": "在附近"},
    "末吉": {"願望": "先難後易", "戀愛": "靜待時機", "健康": "需多休息", "失物": "不易尋回"},
    "凶": {"願望": "阻礙重重", "戀愛": "多生口角", "健康": "慎防疾病", "失物": "恐難尋回"},
    "大凶": {"願望": "切勿妄動", "戀愛": "緣分未到", "健康": "有厄病之憂", "失物": "已遺失"},
}

def draw_random_fortune():
    rand_val = random.random()
    cumulative = 0.0
    for result, prob in FORTUNE_PROBABILITIES:
        cumulative += prob
        if rand_val <= cumulative:
            return result
    return "吉" # Fallback

@router.post("/draw", response_model=FortuneResponse)
def draw_fortune(db: Session = Depends(get_db)):
    result = draw_random_fortune()
    poem = FORTUNE_POEMS.get(result, "")
    details = FORTUNE_DETAILS.get(result, {})
    
    db_record = FortuneRecord(
        result=result,
        poem=poem,
        details=json.dumps(details, ensure_ascii=False)
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record
