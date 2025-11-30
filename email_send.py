import smtplib
import pandas as pd
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email.mime.text import MIMEText
from email.header import Header
from email import encoders
import os
from dotenv import load_dotenv

# =======================
# 환경변수 로드 (.env)
# =======================
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")

SUBJECT = "제목"
BODY = """
내용
"""

# CC 리스트 (필요 없으면 빈 리스트)
CC_LIST = [
    'yujin.cho@datadiving.net'
]


# =======================
# 1. Excel 파일 로드
# =======================
df = pd.read_excel("recipients.xlsx") 


# =======================
# 2. SMTP 연결
# =======================
server = smtplib.SMTP("smtp.gmail.com", 587)
server.starttls()
server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

print("현재 작업 경로:", os.getcwd())


# =======================
# 3. 수신자별 이메일 발송
# =======================
for _, row in df.iterrows():
    name = row["name"]
    receiver = row["email"]
    pdf_file = row["pdf"]

    pdf_path = os.path.join("pdfs", pdf_file)

    if not os.path.exists(pdf_path):
        print(f"❌ PDF 파일 없음: {pdf_path}")
        continue

    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = receiver

    # CC 적용
    if CC_LIST:
        msg["Cc"] = ", ".join(CC_LIST)
        all_receivers = [receiver] + CC_LIST
    else:
        all_receivers = [receiver]

    msg["Subject"] = Header(SUBJECT, "utf-8").encode()
    msg.attach(MIMEText(BODY, "plain", "utf-8"))

    # PDF 첨부
    with open(pdf_path, "rb") as f:
        part = MIMEBase("application", "pdf")
        part.set_payload(f.read())
        encoders.encode_base64(part)

    encoded_filename = Header(pdf_file, "utf-8").encode()
    part.add_header(
        "Content-Disposition",
        f'attachment; filename="{encoded_filename}"'
    )

    msg.attach(part)

    server.sendmail(EMAIL_ADDRESS, all_receivers, msg.as_string())
    print(f"✅ {receiver} 에게 '{pdf_file}' 발송 완료")

server.quit()
print("🎉 모든 이메일 전송 완료")
