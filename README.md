# 🏥 Medical PDF Extraction Bot

A web-based application that allows **non-technical users** to upload medical PDFs and automatically extract structured patient information (dates, patient names, insurance details, etc.).

## ✨ Features

- ✅ **Drag & Drop Upload**: Easy PDF upload for non-technical users
- ✅ **Automatic Data Extraction**: AI-powered extraction of medical fields
- ✅ **Real-time Processing**: Instant results
- ✅ **Medical-Specific Fields**: Extracts dates, patient names, insurance IDs, procedure codes, etc.
- ✅ **Data Quality Metrics**: Shows completeness percentage
- ✅ **Download Results**: Export extracted data as JSON
- ✅ **Beautiful UI**: Modern, intuitive interface

## 📋 Extracted Fields

The bot automatically extracts:

- 👤 Patient Name
- 📅 Date of Birth (DOB)
- 📍 Date of Service (DOS)
- 🏥 Clinical Note Number (CN)
- 🛡️ Insurance Provider & ID
- 👨‍⚕️ Provider Name & NPI
- 🏢 Facility Name
- 💊 Service Type & Procedures
- 💰 Total Charges
- 🔍 Diagnosis Codes (ICD-10)

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API key

### Installation

```bash
# 1. Clone repository
git clone https://github.com/russipou/medical-pdf-bot.git
cd medical-pdf-bot

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up configuration
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### Running the Bot

**Option 1: One-command startup**
```bash
python run_dev.py
```

**Option 2: Manual startup**

Terminal 1 (Backend):
```bash
python backend/app.py
```

Terminal 2 (Frontend):
```bash
# Open frontend/index.html in your browser
```

Then open http://localhost:5000 in your browser.

## 🎯 How It Works

### Step 1: Upload
User uploads a medical PDF via the web interface

### Step 2: Parse
Backend extracts text from PDF pages

### Step 3: Extract
OpenAI's LLM identifies and extracts medical fields

### Step 4: Validate
Results are cleaned and validated

### Step 5: Display
Results shown in a beautiful table, ready to download

## 📊 Example

**Input:** Medical scan authorization letter PDF

**Output:**
```json
{
  "patient_name": "John Smith",
  "date_of_birth": "1985-03-15",
  "date_of_service": "2024-01-10",
  "clinical_note_number": "CN-456789",
  "insurance_provider": "Blue Cross",
  "insurance_id": "BC1234567890",
  "member_id": "M789456",
  "service_type": "MRI Scan",
  "provider_name": "Dr. Emily Johnson",
  "facility_name": "City Medical Center"
}
```

## 🔧 Configuration

Edit `.env` to customize:

```env
OPENAI_API_KEY=sk-...          # Your OpenAI API key
MODEL_NAME=gpt-4               # Use gpt-4 or gpt-3.5-turbo
PORT=5000                      # Backend port
MAX_FILE_SIZE_MB=50            # Max PDF size
```

## 💡 Tips for Best Results

1. **Clear PDFs**: Works best with readable, clearly formatted documents
2. **Medical Records**: Optimized for medical reports, authorization letters, insurance forms
3. **Multiple Uploads**: Process multiple documents separately
4. **Data Export**: Download results for further processing

## 🛠️ For Developers

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/health` | GET | Check backend status |
| `/api/upload` | POST | Upload PDF and extract data |
| `/api/schema` | GET | Get extraction schema |
| `/api/download-template` | GET | Get output template |

### Example Request

```bash
curl -X POST http://localhost:5000/api/upload \
  -F "file=@medical_document.pdf"
```

### Example Response

```json
{
  "success": true,
  "file": "medical_document.pdf",
  "extracted_data": {
    "patient_name": "John Doe",
    "date_of_birth": "1985-03-15",
    ...
  },
  "data_completeness": 85.7,
  "tokens_used": 450
}
```

## 🚨 Troubleshooting

### "Cannot connect to backend"
- Make sure Flask is running: `python backend/app.py`
- Check port 5000 is available
- Try `http://localhost:5000/api/health`

### "OPENAI_API_KEY not provided"
- Copy `.env.example` to `.env`
- Add your OpenAI API key to `.env`
- Restart the backend

### "File upload fails"
- PDF must be under 50 MB
- File must be valid PDF format
- Check browser console for errors

## 📱 Usage Scenarios

### 1. Medical Records Processing
Administrative staff upload patient records → Instant data extraction → Send to system

### 2. Insurance Verification
Upload insurance authorization letters → Extract member ID and coverage info

### 3. Batch Processing
Process multiple medical documents automatically

### 4. Data Entry Automation
Replace manual data entry with instant extraction

## 💰 Cost Optimization

- **Use GPT-3.5**: Change `MODEL_NAME=gpt-3.5-turbo` for lower costs
- **Batch uploads**: Process multiple documents in one session
- **Monitor tokens**: Each extraction shows token usage

## 🔐 Privacy & Security

- ✅ Files are deleted after processing
- ✅ No data stored on server
- ✅ Uses secure CORS configuration
- ✅ All processing is server-side (not sent elsewhere)

## 📞 Support

Need help?
1. Check the troubleshooting section
2. Review the example PDFs
3. Check Flask console output for error details

## 📄 License

MIT License - free to use and modify

## 🙏 Credits

Built with:
- Flask - Web framework
- pdfplumber - PDF parsing
- OpenAI API - LLM extraction

---

**Made for healthcare professionals who need fast, accurate data extraction. 🏥**
