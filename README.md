# PDF-Email-Automation-Script
# PDF 이메일 자동 발송 스크립트

## 개요
이 Python 스크립트는 여러 명의 수신자에게 각기 다른 PDF 파일을 자동으로 발송합니다. 이 스크립트는 각 수신자의 이름에 맞는 PDF 파일을 자동으로 첨부하여 이메일을 발송하는 기능을 제공합니다. 주로 **개인 공문**이나 **수료증**과 같은 맞춤형 문서를 여러 명에게 한 번에 보내는 데 유용합니다.

### 주요 기능:
- 엑셀 파일을 통해 수신자의 이메일 목록을 읽어 각 수신자에게 맞는 PDF를 발송
- PDF 파일명은 수신자의 이름과 매칭
- Gmail SMTP를 사용하여 이메일 발송

## 사용 방법

### 1. **레포지토리 로컬로 가져오기**
먼저, 이 레포지토리를 로컬에 클론합니다:
```bash
git clone https://github.com/yourusername/pdf-email-automation.git
cd pdf-email-automation
```

### 2. 가상환경 만들기
Python 프로젝트에서는 다른 프로젝트들과의 의존성 충돌을 피하기 위해 가상환경을 사용하는 것이 좋습니다. 가상환경을 만들려면 다음 명령어를 실행합니다:

```bash
python -m venv venv
```
가상환경을 활성화하려면:

- Windows:

```bash
venv\Scripts\activate
macOS/Linux:
```
```bash
source venv/bin/activate
```
### 3. 필요한 라이브러리 설치
다음 명령어로 필요한 라이브러리를 설치합니다:

```bash
pip install -r requirements.txt
```
### 4. 파일 준비
a. 엑셀 파일 (recipients.xlsx)
수신자 목록이 포함된 xlsx 파일을 준비합니다. xlsx 파일의 형식은 다음과 같아야 합니다:

```xlsx
name,email
김철수,chulsoo@example.com
이영희,younghee@example.com
박민수,minsu@example.com
```
이 엑셀 파일에 있는 이름과 이메일을 기반으로, 각 수신자에게 맞는 PDF 파일을 보냅니다. PDF 파일 이름은 수신자의 이름과 동일해야 합니다.

b. PDF 파일
pdfs 폴더에 수신자마다 맞는 PDF 파일을 넣습니다. PDF 파일 이름은 반드시 CSV 파일에 있는 수신자의 이름과 동일해야 합니다 (예: 김철수.pdf).

### 5. Gmail SMTP 설정
스크립트를 실행하기 전에, Gmail 계정과 앱 비밀번호를 생성해야 합니다. 아래 절차에 따라 설정을 완료하세요:

- Google 계정에서 2단계 인증을 활성화합니다.

- 앱 비밀번호를 생성합니다.

- 스크립트에서 아래 부분을 수정합니다:

- EMAIL_ADDRESS는 Gmail 주소로 설정

- EMAIL_PASSWORD는 생성된 앱 비밀번호로 설정

### 6. 스크립트 실행
준비가 완료되면 다음 명령어로 스크립트를 실행합니다:

```bash
python send_mail.py
```
스크립트는 CSV 파일을 읽고 각 수신자에게 이름에 맞는 PDF 파일을 첨부하여 이메일을 보냅니다.

### 7. 문제 해결
- PDF 파일 없음: 만약 PDF 파일이 누락된 경우, 스크립트는 경고 메시지를 출력합니다.

- SMTP 인증 오류: 앱 비밀번호가 정확한지 확인하고, 2단계 인증이 활성화되어 있는지 확인하세요.

### 8.  예시 출력
성공적으로 이메일이 발송되면 스크립트는 다음과 같은 출력을 표시합니다:

```css
Sent to chulsoo@example.com (김철수) attached 김철수.pdf
```