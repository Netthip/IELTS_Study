# GitHub Setup Guide (เก็บไว้ดูตอนหลง)

## ครั้งแรก — Setup repository (ทำครั้งเดียว ~5 นาที)

### 1. เปิด GitHub Desktop
Start menu → ค้นหา "GitHub Desktop" → เปิด

### 2. Add this folder
- เมนูบน: **File → Add Local Repository...**
- คลิก **Choose...** → ไปที่ `Documents → IELTS_Study` → กด **Select Folder**
- จะขึ้นข้อความ "This directory does not appear to be a Git repository"
- คลิกลิงก์ฟ้า **"create a repository"**

### 3. Configure repository
- **Name:** `IELTS_Study` (ตั้งไว้แล้ว ไม่ต้องแก้)
- **Description:** `My IELTS Band 6+ journey` (ใส่หรือไม่ใส่ก็ได้)
- **Local path:** อย่าแก้ — ปล่อยไว้เลย
- **Git Ignore:** เลือก `None` (จีโฮทำให้แล้ว)
- **License:** None
- คลิก **Create Repository**

### 4. First commit
- ด้านซ้ายล่างจะเห็นช่อง **Summary** — พิมพ์:
  ```
  Initial commit — Week 1 begins 🎁
  ```
- คลิกปุ่มฟ้า **Commit to main**

### 5. Publish to GitHub
- ด้านบนคลิก **Publish repository**
- **Keep this code private** → **ติ๊กถูก ✓** (สำคัญ! ไม่ให้คนอื่นเห็น)
- คลิก **Publish Repository**

✅ เสร็จ! ตอนนี้โฟลเดอร์ IELTS_Study อยู่บน GitHub แล้ว (เป็น private)

---

## ทุกครั้งหลังจากนี้ — Save progress (~30 วินาที)

หลังจบ session การเรียนแต่ละครั้ง:

1. เปิด **GitHub Desktop**
2. จะเห็นไฟล์ที่เปลี่ยนแปลงโชว์ทางซ้าย
3. ช่อง **Summary** ด้านล่างซ้าย — พิมพ์ข้อความสั้น ๆ เช่น:
   - `Week 1 Mon — Speaking session`
   - `Week 1 Tue — Vocab: 5 new words`
   - `Week 1 Thu — Task 1 first attempt`
4. คลิก **Commit to main**
5. คลิก **Push origin** ด้านบน (หรือกด `Ctrl + P`)

✅ ขึ้น GitHub เรียบร้อย — มี backup ทุกอย่างที่เรียน

---

## ดูประวัติย้อนหลัง

- ใน GitHub Desktop → tab **History** ทางซ้าย
- เห็นทุก commit เรียงตามวันเวลา
- คลิกแต่ละ commit → เห็นว่าวันนั้นเปลี่ยนอะไรไป

หรือเปิดบนเว็บ:
- คลิก **Repository → View on GitHub** ใน GitHub Desktop
- เห็น repo บนเว็บ คลิกเข้าไปแต่ละไฟล์ ดูประวัติได้

---

## ถ้าเจอปัญหา

| ปัญหา | แก้ยังไง |
|--------|----------|
| ปุ่ม Publish ไม่กด | ลองออกแล้วเข้า GitHub Desktop ใหม่ |
| ติด "Authentication failed" | File → Options → Accounts → Sign in อีกครั้ง |
| ไฟล์ใหญ่เกิน push ไม่ขึ้น | บอกจีโฮ จะแนะนำ Git LFS |

---

## เคล็ดลับ (อ่านตอนว่าง)

- **Commit message** ควรเขียนสั้น ๆ บอกว่าทำอะไร ไม่ใช่บอกชื่อไฟล์
  - ❌ "edited task1_practice.md"
  - ✅ "Week 2 Thu — improved Task 1, used 'percentage' correctly"
- **Push บ่อย ๆ** = ปลอดภัย ถ้าคอมพัง ยังมี backup
- ดูตัวเองย้อนหลัง 3 เดือนจะภูมิใจมาก 💪
