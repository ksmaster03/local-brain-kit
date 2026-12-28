# คู่มือติดตั้ง local-brain-kit

คู่มือนี้สำหรับผู้ที่ติดตั้งระบบบน Windows 11 เป็นครั้งแรก ทำตามลำดับจากบทที่ 1 ถึง 6 แล้วระบบจะพร้อมใช้งาน บทที่ 7 เป็นต้นไปใช้เปิดดูเมื่อต้องการ

**เมื่อติดตั้งเสร็จจะได้**

- หน้าเว็บสำหรับค้นและถามเอกสารในเครื่องของคุณ
- Claude Code ที่ค้นเอกสารชุดเดียวกันได้
- สกิลพร้อมใช้ 40 ตัว และคำสั่ง `/find-skill` สำหรับค้นจากคลัง 20,233 ตัว

## 1. ตรวจเครื่องก่อนติดตั้ง

| รายการ | ที่ต้องการ | วิธีตรวจ |
|---|---|---|
| ระบบปฏิบัติการ | Windows 11 | กด `Win + R` พิมพ์ `winver` |
| RAM | ว่างราว 4 GB ขณะใช้งาน | Task Manager > Performance > Memory |
| พื้นที่ดิสก์ | แนะนำให้ว่าง 15 GB ขึ้นไป | File Explorer > This PC |
| Virtualization | ต้องเป็น Enabled | Task Manager > Performance > CPU |
| สิทธิ์ | ติดตั้งโปรแกรมได้ | สอบถามฝ่าย IT ถ้าเป็นเครื่องบริษัท |
| อินเทอร์เน็ต | ใช้ตอนติดตั้ง และตอนใช้ Claude Code | |

ถ้า Virtualization เป็น Disabled ต้องเปิดใน BIOS/UEFI ก่อน เพราะ Docker Desktop ต้องใช้ ชื่อเมนูต่างกันตามยี่ห้อเครื่อง มักใช้คำว่า Intel VT-x, Intel Virtualization Technology หรือ AMD SVM

**สิ่งที่จะถูกดาวน์โหลด**

| รายการ | ขนาดโดยประมาณ |
|---|---|
| โมเดล AI 2 ตัว | 3.3 GB |
| ฐานข้อมูล seekdb | 0.8 GB |
| ชุด local-brain-kit | 0.1 GB (แตกแล้ว 0.23 GB) |
| Python packages | 0.2 GB |
| โปรแกรมในบทที่ 2 | ขึ้นกับรุ่น |

## 2. ติดตั้งโปรแกรมที่จำเป็น

### 2.1 เปิด PowerShell

คลิกขวาที่ปุ่ม Start แล้วเลือก **Terminal** หรือ **Windows PowerShell** ทุกคำสั่งในคู่มือนี้พิมพ์ในหน้าต่างนี้

### 2.2 ติดตั้ง

รันทีละบรรทัด รอให้เสร็จก่อนรันบรรทัดถัดไป ถ้า Windows ถามสิทธิ์ให้กด Yes

```powershell
winget install --id Docker.DockerDesktop -e
winget install --id Ollama.Ollama -e
winget install --id astral-sh.uv -e
winget install --id Git.Git -e
winget install --id Anthropic.ClaudeCode -e
```

| โปรแกรม | ใช้ทำอะไร | ข้ามได้ไหม |
|---|---|---|
| Docker Desktop | รันฐานข้อมูลสำหรับค้นหา | ไม่ได้ |
| Ollama | รันโมเดล AI ในเครื่อง | ไม่ได้ |
| uv | ติดตั้งและรัน Python | ไม่ได้ |
| Git | ดาวน์โหลดและอัปเดตชุดนี้ | ได้ ถ้าใช้ไฟล์ ZIP |
| Claude Code | ใช้สกิลและค้นเอกสารผ่าน Claude | ได้ ถ้าใช้แค่หน้าเว็บ |

Docker Desktop มีเงื่อนไขค่าใช้จ่ายสำหรับองค์กรขนาดใหญ่ ตรวจเงื่อนไขล่าสุดที่ docker.com ก่อนใช้ในบริษัท

### 2.3 รีสตาร์ตเครื่อง แล้วเปิดโปรแกรมครั้งแรก

1. **รีสตาร์ต Windows** หนึ่งครั้ง
2. เปิด **Docker Desktop** ยอมรับเงื่อนไข แล้วรอจนสถานะเป็น **Engine running** ถ้าโปรแกรมขอให้ติดตั้งหรืออัปเดต WSL ให้ทำตามที่แจ้ง
3. เปิด **Ollama** จากเมนู Start จะเห็นไอคอนที่มุมขวาล่างของจอ
4. ถ้าใช้ Claude Code ให้เปิด PowerShell พิมพ์ `claude` แล้วล็อกอินตามขั้นตอนบนจอ ต้องมีบัญชีที่ใช้ Claude Code ได้ เสร็จแล้วพิมพ์ `/exit`

### 2.4 ตรวจว่าโปรแกรมพร้อม

เปิด PowerShell **หน้าต่างใหม่** แล้วรัน

```powershell
docker info --format "{{.ServerVersion}}"
ollama list
uv --version
git --version
claude --version
```

ทุกบรรทัดต้องตอบกลับโดยไม่มีข้อผิดพลาด `ollama list` ที่มีแต่หัวตารางถือว่าปกติ เพราะยังไม่มีโมเดล ถ้าขึ้นว่าไม่รู้จักคำสั่ง ให้ปิดแล้วเปิด PowerShell ใหม่

## 3. ดาวน์โหลดชุดติดตั้ง

ในคู่มือนี้ติดตั้งที่ `D:\local-brain-kit` ถ้าเครื่องไม่มีไดรฟ์ D: ให้ใช้ `C:\local-brain-kit` และเปลี่ยนในทุกคำสั่ง ควรใช้ path สั้น เพราะบางไฟล์ในคลังมีชื่อยาว และไม่ควรวางในโฟลเดอร์ที่ซิงก์กับ OneDrive เพราะมีไฟล์กว่า 35,000 ไฟล์

เลือกทำวิธีใดวิธีหนึ่ง

### วิธี A: ใช้ Git (แนะนำ เพราะอัปเดตง่าย)

ต้องได้รับสิทธิ์เข้าถึง repository บน GitHub ก่อน ครั้งแรกจะมีหน้าต่างให้ล็อกอิน GitHub

```powershell
cd D:\
git clone -c core.longpaths=true https://github.com/ksmaster03/local-brain-kit.git
```

### วิธี B: ใช้ไฟล์ ZIP

ใช้ไฟล์ ZIP ที่ได้รับ หรือกด **Code > Download ZIP** ในหน้า GitHub แล้วรันคำสั่งนี้ แก้ path ในบรรทัดแรกให้ตรงกับไฟล์ของคุณ

```powershell
$zip = "$env:USERPROFILE\Downloads\local-brain-kit-main.zip"
Add-Type -AssemblyName System.IO.Compression.FileSystem
[IO.Compression.ZipFile]::ExtractToDirectory($zip, "D:\")
Rename-Item "D:\local-brain-kit-main" "local-brain-kit"
```

อย่าแตกไฟล์ด้วยคำสั่ง `tar` เพราะจะข้ามไฟล์ที่ชื่อไม่ใช่ภาษาอังกฤษ

### ตรวจว่าไฟล์มาครบ

```powershell
cd D:\local-brain-kit
Test-Path .\install.ps1, .\library\index.csv, .\skills
```

ต้องได้ `True` สามบรรทัด

## 4. เตรียมโฟลเดอร์เอกสาร

เลือกโฟลเดอร์ที่ต้องการให้ระบบค้น เช่น `D:\Documents` ระบบอ่านโฟลเดอร์ย่อยให้ด้วย และไม่แก้ไขไฟล์ต้นฉบับ

| ชนิดไฟล์ | รองรับ |
|---|---|
| `.md` `.txt` `.docx` | ได้ |
| `.pdf` ที่เลือกข้อความได้ | ได้ |
| `.pdf` ที่เป็นภาพสแกน | ไม่ได้ ต้องทำ OCR ก่อน |
| `.xlsx` `.pptx` `.doc` และรูปภาพ | ไม่ได้ แปลงเป็น PDF หรือ `.docx` ก่อน |

- ครั้งแรกแนะนำให้ใช้โฟลเดอร์เล็กที่มีเอกสารไม่กี่ไฟล์ก่อน เช่น `D:\Documents\Test` แล้วค่อยเพิ่มตามบทที่ 8
- อย่าใส่เอกสารที่ไม่ต้องการให้ผู้ใช้เครื่องนี้ค้นเจอ เพราะหน้าเว็บไม่มีระบบล็อกอิน

## 5. รันตัวติดตั้ง

ตรวจว่า Docker Desktop และ Ollama เปิดอยู่ แล้วเลือกคำสั่งให้ตรงกับการใช้งาน เปลี่ยน `D:\Documents` เป็นโฟลเดอร์จากบทที่ 4

**เลือกก่อนรัน:** เมื่อใช้ผ่าน Claude Code คำถามและข้อความส่วนที่ค้นเจอจากเอกสารจะถูกส่งไปยังบริการ Claude ถ้าเอกสารห้ามออกนอกเครื่อง ให้ใช้แบบที่ 2

### แบบที่ 1: ใช้ทั้งหน้าเว็บและ Claude Code

```powershell
cd D:\local-brain-kit
powershell -ExecutionPolicy Bypass -File install.ps1 -Notes "D:\Documents" -Sync
```

### แบบที่ 2: ใช้เฉพาะหน้าเว็บ เอกสารไม่ออกนอกเครื่อง

ใช้แบบนี้เมื่อไม่ได้ติดตั้ง Claude Code ด้วย

```powershell
cd D:\local-brain-kit
powershell -ExecutionPolicy Bypass -File install.ps1 -Notes "D:\Documents" -Sync -SkipMcp -SkipSkills
```

### ตัวเลือกทั้งหมด

| ตัวเลือก | ผล | ใช้เมื่อ |
|---|---|---|
| `-Notes "..."` | กำหนดโฟลเดอร์เอกสาร | จำเป็นในครั้งแรก |
| `-Sync` | อัปเดตดัชนีเองทุก 30 นาที | มีการเพิ่มหรือแก้เอกสารบ่อย |
| `-SkipMcp` | ไม่เชื่อมกับ Claude Code | ไม่มี Claude Code หรือเอกสารห้ามออกนอกเครื่อง |
| `-SkipSkills` | ไม่ติดตั้งสกิล | ใช้แค่ค้นเอกสาร |

**สิ่งที่จะเห็นบนจอ**

| ข้อความ | กำลังทำอะไร |
|---|---|
| `Checking prerequisites` | ตรวจว่ามีโปรแกรมครบ |
| `Configuration` | สร้างไฟล์ `config.toml` |
| `Starting the search database` | ดาวน์โหลดและเปิดฐานข้อมูล |
| `Downloading local AI models` | ดาวน์โหลดโมเดล เป็นขั้นที่นานที่สุด |
| `Installing Python packages` | ติดตั้งส่วนประกอบ |
| `Indexing your documents` | อ่านเอกสารทั้งหมด นานตามจำนวนไฟล์ |
| `Installing AI skills` | ติดตั้งสกิล 41 ตัว (รวม `/find-skill`) |
| `Connecting to Claude Code` | เชื่อมกับ Claude Code |
| `Done` | เสร็จสมบูรณ์ |

ช่วง `Indexing your documents` ครั้งแรกอาจขึ้นว่าติดต่อฐานข้อมูลไม่ได้ ตามด้วย `not ready yet, retry 1/12` **เป็นเรื่องปกติ** ฐานข้อมูลกำลังเริ่มทำงาน ตัวติดตั้งจะลองใหม่เองจนกว่าจะสำเร็จ

ถ้าหยุดกลางคัน แก้ตามบทที่ 9 แล้วรันคำสั่งเดิมซ้ำได้ ตัวติดตั้งไม่เขียนทับ `config.toml` และสกิลที่มีอยู่แล้ว

## 6. ตรวจว่าใช้งานได้

### 6.1 สถานะระบบ

```powershell
cd D:\local-brain-kit
$env:PYTHONUTF8 = "1"
uv run --no-dev python -m local_brain.cli stats
```

ต้องเห็นจำนวนเอกสารมากกว่า 0 และทั้ง `seekdb` กับ `Ollama` ขึ้นว่า **ทำงาน**

### 6.2 หน้าเว็บ

```powershell
uv run --no-dev python -m local_brain.cli serve
```

เปิดเบราว์เซอร์ไปที่ http://127.0.0.1:8765 แล้วค้นคำที่รู้ว่ามีในเอกสาร ต้องเจอพร้อมชื่อไฟล์ จากนั้นลองกดสรุป คำตอบต้องมีเลขอ้างอิง เช่น [1] ปิดหน้าเว็บด้วย `Ctrl + C` ใน PowerShell

![ผลการค้นหาบนหน้าเว็บ](screenshot-search.png)

![คำตอบพร้อมแหล่งอ้างอิง](screenshot-answer.png)

### 6.3 Claude Code (ข้ามถ้าติดตั้งแบบที่ 2)

เปิด PowerShell หน้าต่างใหม่ พิมพ์ `claude` แล้วทดสอบ

1. พิมพ์ `/mcp` ต้องเห็น `local-brain` และสถานะเชื่อมต่อแล้ว
2. ถามว่า "ค้นในคลังเอกสารของฉันเรื่อง ..." ใส่หัวข้อที่มีจริง
3. พิมพ์ `/find-skill` ตามด้วยงานที่ต้องการ เช่น ตรวจสัญญาเช่าออฟฟิศ

Claude Code จะขออนุญาตก่อนใช้เครื่องมือครั้งแรก อ่านแล้วกดอนุญาตถ้าตรงกับที่ต้องการ

### 6.4 การอัปเดตอัตโนมัติ (ถ้าใช้ `-Sync`)

```powershell
Get-ScheduledTask LocalBrainSync
```

ต้องเห็นสถานะ `Ready` หรือ `Running` ผลการทำงานอยู่ในไฟล์ `logs\sync.log`

## 7. ใช้งานประจำวัน

**หลังเปิดเครื่อง** ต้องให้ Docker Desktop และ Ollama ทำงานก่อน แนะนำให้ตั้ง Docker Desktop เปิดเองที่ Settings > General > Start Docker Desktop when you sign in ฐานข้อมูลจะเริ่มเองเมื่อ Docker ทำงาน ส่วน Ollama ถ้าไม่เห็นไอคอนที่มุมขวาล่างของจอ ให้เปิดจากเมนู Start

| ต้องการ | คำสั่ง (รันใน `D:\local-brain-kit`) |
|---|---|
| เปิดหน้าเว็บ | `uv run --no-dev python -m local_brain.cli serve` |
| อัปเดตเอกสารทันที | `uv run --no-dev python -m local_brain.cli ingest` |
| สร้างดัชนีใหม่ทั้งหมด | `uv run --no-dev python -m local_brain.cli ingest --full` |
| ดูสถานะ | `uv run --no-dev python -m local_brain.cli stats` |
| ค้นสกิล | `uv run --no-project python scripts/find_skill.py "contract review"` |

คำอธิบายสกิลจากชุมชนส่วนใหญ่เป็นภาษาอังกฤษ ถ้าค้นเองให้ใช้คำอังกฤษ ส่วน `/find-skill` ใน Claude Code พิมพ์ภาษาไทยได้

## 8. ปรับแต่ง

เปิดไฟล์ตั้งค่าด้วยคำสั่งนี้ แก้แล้วบันทึก

```powershell
notepad D:\local-brain-kit\config.toml
```

### เพิ่มหรือเปลี่ยนโฟลเดอร์เอกสาร

แก้บรรทัด `sources` ใช้เครื่องหมาย `/` ใน path

```toml
sources = ["D:/Documents", "D:/Policies"]
```

แล้วรัน `ingest` เพื่ออ่านโฟลเดอร์ใหม่

### เอาโฟลเดอร์ออก หรือลบเอกสารออกจากการค้นให้หมด

**การลบโฟลเดอร์ออกจาก `sources` อย่างเดียวไม่พอ** เอกสารที่เคยอ่านไว้จะยังค้นเจอ ต้องล้างดัชนีแล้วสร้างใหม่ หลังแก้ `config.toml` แล้วให้รัน

```powershell
cd D:\local-brain-kit
docker compose down -v
powershell -ExecutionPolicy Bypass -File install.ps1
```

ไม่ต้องใส่ `-Notes` เพราะโฟลเดอร์อยู่ใน `config.toml` แล้ว แต่ถ้าติดตั้งแบบที่ 2 ให้ใส่ `-SkipMcp -SkipSkills` เหมือนเดิม เอกสารต้นฉบับไม่ถูกลบ ใช้วิธีเดียวกันเมื่อลบไฟล์พร้อมกันเกินครึ่งของโฟลเดอร์ เพราะระบบจะระงับการลบไว้ก่อนเพื่อกันข้อมูลหายโดยไม่ตั้งใจ

### ใช้โมเดลที่แม่นขึ้นแต่ช้าลง

โมเดลเริ่มต้นตอบเร็ว แต่บางครั้งแต่งคำตอบเมื่อไม่มีข้อมูล ในชุดทดสอบของผู้พัฒนา `iapp/chinda-qwen3-4b` ตอบถูกมากกว่าและใช้เวลานานกว่าราว 3 ถึง 4 เท่าเมื่อรันบน CPU

```powershell
ollama pull iapp/chinda-qwen3-4b
```

แล้วแก้ใน `config.toml`

```toml
llm = "iapp/chinda-qwen3-4b"
```

### ติดตั้งสกิลเพิ่มถาวร

```powershell
Copy-Item D:\local-brain-kit\skills\pricing-strategy "$env:USERPROFILE\.claude\skills\" -Recurse
```

เปลี่ยน `pricing-strategy` เป็นชื่อสกิลที่ต้องการ แล้วเปิด Claude Code ใหม่ ติดตั้งเฉพาะตัวที่ใช้บ่อย ถ้าใส่มากเกินไป AI จะเลือกสกิลได้แย่ลง

### เปิดหรือปิดการอัปเดตอัตโนมัติ

```powershell
powershell -ExecutionPolicy Bypass -File scripts\install-sync-task.ps1 -Minutes 60
powershell -ExecutionPolicy Bypass -File scripts\install-sync-task.ps1 -Uninstall
```

บรรทัดแรกตั้งให้ทำงานทุก 60 นาที บรรทัดที่สองปิดการทำงาน

## 9. แก้ปัญหา

| อาการ | สาเหตุ | วิธีแก้ |
|---|---|---|
| `'docker' not found` หรือโปรแกรมอื่น not found | ยังไม่ได้ติดตั้ง หรือเปิด PowerShell ค้างไว้ก่อนติดตั้ง | ทำบทที่ 2 แล้วเปิด PowerShell ใหม่ |
| `docker compose failed` | Docker Desktop ยังไม่พร้อม | รอจนขึ้น Engine running แล้วรันซ้ำ |
| `port is already allocated` | พอร์ต 32881 ถูกใช้อยู่ | ดูหัวข้อ "เปลี่ยนพอร์ต" ด้านล่าง |
| `Ollama is not running` | ยังไม่ได้เปิด Ollama | เปิดจากเมนู Start แล้วรันซ้ำ |
| `Folder not found` | path เอกสารผิด | คัดลอก path จากแถบที่อยู่ของ File Explorer |
| `Indexing failed` | ฐานข้อมูลหรือ Ollama ไม่ตอบ | ตรวจว่าทั้งสองโปรแกรมเปิดอยู่ แล้วรันซ้ำ |
| หน้าเว็บเปิดไม่ได้ | ปิด PowerShell ที่รัน `serve` ไปแล้ว | รัน `serve` ใหม่ และเปิดหน้าต่างค้างไว้ |
| พอร์ต 8765 ถูกใช้อยู่ | มีโปรแกรมอื่นใช้ | เพิ่ม `--port 8766` ท้ายคำสั่ง `serve` แล้วเปิด http://127.0.0.1:8766 |
| ค้นไม่เจอไฟล์ที่เพิ่งเพิ่ม | ดัชนียังไม่อัปเดต | รัน `ingest` |
| PDF บางไฟล์ค้นไม่เจอ | เป็นภาพสแกน | ทำ OCR ให้เลือกข้อความได้ก่อน |
| ยังค้นเจอเอกสารที่ลบหรือเอาออกแล้ว | ดัชนีเดิมยังอยู่ | ล้างดัชนีตามบทที่ 8 |
| สรุปคำตอบช้า | โมเดลกำลังโหลด หรือเครื่องมี RAM ว่างน้อย | ครั้งถัดไปจะเร็วขึ้น ปิดโปรแกรมที่ไม่ใช้ |
| ภาษาไทยใน PowerShell เพี้ยน | การเข้ารหัสของหน้าต่าง | รัน `$env:PYTHONUTF8 = "1"` หรือใช้หน้าเว็บ |
| `/mcp` ไม่เห็น `local-brain` | ข้ามขั้นตอนเชื่อมต่อ หรือเปิด Claude Code ค้างไว้ | เปิด Claude Code ใหม่ ถ้ายังไม่เห็นให้รัน `install.ps1` ซ้ำโดยไม่ใส่ `-SkipMcp` |
| `Filename too long` ตอน clone | path ปลายทางยาว | ใช้คำสั่งในบทที่ 3 และติดตั้งที่ path สั้น |

### เปลี่ยนพอร์ตฐานข้อมูล

```powershell
cd D:\local-brain-kit
Set-Content .env "SEEKDB_PORT=32990" -Encoding ascii
notepad config.toml
```

ใน `config.toml` แก้ `port = 32881` เป็น `port = 32990` บันทึก แล้วรัน `install.ps1` ซ้ำ

### ข้อมูลที่ควรส่งเมื่อขอความช่วยเหลือ

ส่งข้อความผิดพลาดทั้งหมดบนจอ พร้อมผลของคำสั่งนี้ ตรวจก่อนส่ง เพราะมีชื่อโฟลเดอร์ของคุณ

```powershell
uv run --no-dev python -m local_brain.cli stats
docker compose ps
docker compose logs --tail 50
```

## 10. อัปเดต ย้ายเครื่อง และถอนการติดตั้ง

### อัปเดตเป็นรุ่นใหม่

```powershell
cd D:\local-brain-kit
git pull
powershell -ExecutionPolicy Bypass -File install.ps1
```

การตั้งค่าและสกิลเดิมจะไม่ถูกเขียนทับ ถ้าติดตั้งแบบที่ 2 ให้ใส่ `-SkipMcp -SkipSkills` ท้ายบรรทัดสุดท้าย ถ้าติดตั้งจาก ZIP ให้แตกชุดใหม่ลงโฟลเดอร์ใหม่ แล้วคัดลอก `config.toml` เดิมมาวาง จากนั้นทำตามหัวข้อถัดไป

### ย้ายโฟลเดอร์ติดตั้ง

Claude Code, `/find-skill` และการอัปเดตอัตโนมัติจำ path เดิมไว้ ต้องลงทะเบียนใหม่

```powershell
claude mcp remove local-brain --scope user
Remove-Item "$env:USERPROFILE\.claude\skills\find-skill" -Recurse
powershell -ExecutionPolicy Bypass -File install.ps1 -Sync
```

รันในโฟลเดอร์ใหม่ และใส่ `-Sync` เฉพาะเมื่อใช้การอัปเดตอัตโนมัติ

### ย้ายไปเครื่องใหม่

ติดตั้งตามคู่มือนี้บนเครื่องใหม่ และคัดลอกโฟลเดอร์เอกสารไป ไม่ต้องย้ายฐานข้อมูล เพราะระบบสร้างดัชนีใหม่จากเอกสารได้

### ถอนการติดตั้ง

```powershell
cd D:\local-brain-kit
powershell -ExecutionPolicy Bypass -File scripts\install-sync-task.ps1 -Uninstall
claude mcp remove local-brain --scope user
docker compose down -v
ollama rm embeddinggemma qwen3.5:2b
```

`docker compose down -v` ลบดัชนีค้นหาทั้งหมด แต่ไม่ลบเอกสารต้นฉบับ ข้ามบรรทัด `ollama rm` ถ้าโปรแกรมอื่นใช้โมเดลเหล่านี้ จากนั้นลบโฟลเดอร์ `D:\local-brain-kit` และสกิลที่ไม่ใช้ใน `%USERPROFILE%\.claude\skills`

## 11. ข้อมูลไปอยู่ที่ไหน

| การใช้งาน | ข้อมูลออกนอกเครื่องหรือไม่ |
|---|---|
| ค้นและสรุปผ่านหน้าเว็บ | ไม่ออก |
| สร้างดัชนีเอกสาร | ไม่ออก |
| ค้นผ่าน Claude Code | **ออก** ข้อความส่วนที่ค้นเจอและคำถามจะส่งไปยังบริการ Claude |
| ติดตั้งและอัปเดต | ดาวน์โหลดโปรแกรมและโมเดล ไม่ส่งเอกสาร |

- ถ้าเอกสารห้ามออกนอกเครื่อง ติดตั้งด้วย `-SkipMcp` และใช้เฉพาะหน้าเว็บ
- ฐานข้อมูลและหน้าเว็บเปิดเฉพาะในเครื่องนี้และไม่มีรหัสผ่าน ห้ามเปิดพอร์ตออกเครือข่ายหรืออินเทอร์เน็ต
- ดัชนีมีข้อความจากเอกสารของคุณ ควรเปิด BitLocker และล็อกหน้าจอเมื่อไม่ใช้เครื่อง
- สกิลจากชุมชนเขียนโดยบุคคลภายนอกและคัดกรองด้วยโปรแกรม อ่านคำสั่งที่ AI ขออนุญาตก่อนกดยอมรับทุกครั้ง

## 12. รายการตรวจรับ

- [ ] `stats` แสดงจำนวนเอกสารมากกว่า 0 และทั้งสองบริการทำงาน
- [ ] หน้าเว็บค้นคำภาษาไทยแล้วเจอไฟล์ที่ถูกต้อง
- [ ] กดสรุปแล้วได้คำตอบพร้อมเลขอ้างอิง
- [ ] (แบบที่ 1) Claude Code เห็น `local-brain` ใน `/mcp`
- [ ] (แบบที่ 1) `/find-skill` ค้นสกิลได้
- [ ] รีสตาร์ตเครื่องแล้วยังค้นได้
- [ ] ผู้ใช้ทราบว่าข้อความจะส่งไปยัง Claude เมื่อใช้ผ่าน Claude Code
