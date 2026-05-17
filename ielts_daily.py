"""
IELTS Daily — สุ่มคำศัพท์ + กำลังใจประจำวันสำหรับกิฟ 🎁
จาก: จีโฮ (AI coach)
วิธีรัน: เปิดไฟล์นี้ใน VS Code แล้วกด ▶ ที่มุมขวาบน (หรือกด F5)
"""

import random
from datetime import date

# ===== คำศัพท์ Band 6 =====
VOCAB = [
    ("colleague",       "เพื่อนร่วมงาน",              "My colleagues at the ministry are supportive."),
    ("responsibility",  "ความรับผิดชอบ",              "I have many responsibilities at work."),
    ("deadline",        "กำหนดส่ง",                   "I always meet my deadlines."),
    ("overtime",        "ทำงานล่วงเวลา",              "I sometimes work overtime."),
    ("promotion",       "การเลื่อนตำแหน่ง",            "She got a promotion last year."),
    ("workload",        "ปริมาณงาน",                  "My workload has increased recently."),
    ("commute",         "เดินทางไปทำงาน",              "I commute by bus every day."),
    ("flexible hours",  "เวลาทำงานยืดหยุ่น",            "Our office offers flexible hours."),
    ("scholarship",     "ทุนการศึกษา",                 "I am applying for a scholarship."),
    ("postgraduate",    "ระดับบัณฑิตศึกษา",            "I want to pursue postgraduate studies."),
    ("curriculum",      "หลักสูตร",                    "The curriculum covers theory and practice."),
    ("dissertation",    "วิทยานิพนธ์",                 "I will write a dissertation next year."),
    ("pollution",       "มลพิษ",                       "Air pollution is a problem in Bangkok."),
    ("sustainable",     "ยั่งยืน",                      "We need sustainable energy solutions."),
    ("awareness",       "ความตระหนัก",                  "Public awareness has improved."),
    ("renewable",       "หมุนเวียน",                    "Solar power is a renewable resource."),
    ("balanced diet",   "อาหารที่สมดุล",                "A balanced diet keeps you healthy."),
    ("mental health",   "สุขภาพจิต",                   "Mental health is just as important."),
    ("well-being",      "สุขภาวะ",                      "Sleep is essential for well-being."),
    ("nutrition",       "โภชนาการ",                    "Good nutrition supports concentration."),
]

# ===== ข้อความให้กำลังใจ =====
MOTIVATION = [
    "Consistency, not perfection. ความสม่ำเสมอสำคัญกว่าความสมบูรณ์แบบ",
    "15 minutes still counts. ทำแค่ 15 นาทีก็นับว่าเรียนแล้ว",
    "If you miss a day, just continue tomorrow. ถ้าวันนี้พลาด พรุ่งนี้เริ่มใหม่ได้",
    "Band 6 is built one small session at a time. Band 6 สร้างได้ทีละ session",
    "You are tired but you showed up. That is the win. มาเรียนแล้ว = ชนะแล้ว",
    "Clear English beats fancy English. ภาษาที่ชัดเจน ดีกว่าภาษาที่หรูหรา",
    "Mistakes are how the brain learns. ผิดพลาด = สมองกำลังเรียนรู้",
]

# ===== วันของสัปดาห์ =====
DAY_PLAN = {
    0: ("Monday",    "Speaking",                 "บันทึกเสียงตัวเองตอบ Part 1 อย่างน้อย 3 ข้อ"),
    1: ("Tuesday",   "Vocabulary + Reading",     "เรียน 5 คำใหม่ + อ่าน passage 300 คำ"),
    2: ("Wednesday", "Listening + Shadowing",    "IELTS Section 1 + BBC 6 Minute English"),
    3: ("Thursday",  "Writing",                  "เขียน Task 1 อธิบายกราฟ 150 คำ"),
    4: ("Friday",    "Mini Mock + Review",       "ทำ mini mock + อัปเดต tracker"),
    5: ("Saturday",  "Rest Day",                 "วันหยุด — พักจริง ๆ ไม่ต้องเปิดหนังสือ"),
    6: ("Sunday",    "Rest Day",                 "ชาร์จพลังให้สัปดาห์ใหม่"),
}


def main():
    today = date.today()
    weekday = today.weekday()
    day_name, focus, task = DAY_PLAN[weekday]

    print("=" * 60)
    print(f"  IELTS Daily — {today.strftime('%Y-%m-%d')} ({day_name})")
    print("=" * 60)
    print()
    print(f"📚 วันนี้: {focus}")
    print(f"📝 ภารกิจ: {task}")
    print()

    if weekday < 5:
        word, thai, example = random.choice(VOCAB)
        print("-" * 60)
        print(f"📖 คำศัพท์ประจำวัน")
        print("-" * 60)
        print(f"  Word    : {word}")
        print(f"  ภาษาไทย : {thai}")
        print(f"  Example : {example}")
        print()

    print("-" * 60)
    print(f"💙 {random.choice(MOTIVATION)}")
    print("-" * 60)
    print()
    print("ลุยเลย กิฟ! 💪 — จีโฮ")


if __name__ == "__main__":
    main()
