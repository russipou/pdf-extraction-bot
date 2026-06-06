"""
Flask Backend for Medical PDF Extraction Bot
Provides REST API endpoints for file upload and data extraction
"""

import os
import json
from pathlib import Path
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from backend.pdf_parser import MedicalPDFParser
from backend.medical_extractor import MedicalDataExtractor

load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', './uploads')
MAX_FILE_SIZE = int(os.getenv('MAX_FILE_SIZE_MB', 50)) * 1024 * 1024
ALLOWED_EXTENSIONS = {'pdf'}

# Ensure upload folder exists
Path(UPLOAD_FOLDER).mkdir(exist_ok=True)

# Initialize extractors
medical_extractor = MedicalDataExtractor()


def allowed_file(filename):
    """Check if file is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        "status": "online",
        "service": "Medical PDF Extraction Bot",
        "version": "1.0.0"
    }), 200


@app.route('/api/upload', methods=['POST'])
def upload_pdf():
    """
    Upload a PDF and extract medical data.
    
    Expected: multipart/form-data with 'file' field
    Returns: JSON with extracted medical data
    """
    
    try:
        # Check if file is in request
        if 'file' not in request.files:
            return jsonify({
                "success": False,
                "error": "No file provided. Please upload a PDF."
            }), 400
        
        file = request.files['file']
        
        # Check if file has a name
        if file.filename == '':
            return jsonify({
                "success": False,
                "error": "No file selected. Please choose a PDF."
            }), 400
        
        # Check file type
        if not allowed_file(file.filename):
            return jsonify({
                "success": False,
                "error": "Invalid file type. Please upload a PDF file."
            }), 400
        
        # Check file size
        file.seek(0, os.SEEK_END)
        file_size = file.tell()
        file.seek(0)
        
        if file_size > MAX_FILE_SIZE:
            return jsonify({
                "success": False,
                "error": f"File too large. Maximum size is {os.getenv('MAX_FILE_SIZE_MB')} MB."
            }), 400
        
        # Save file securely
        filename = secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(file_path)
        
        print(f"📄 File uploaded: {filename}")
        
        # Parse PDF
        try:
            parser = MedicalPDFParser(file_path)
            pdf_text = parser.extract_full_text()
            metadata = parser.get_metadata()
            
            print(f"✅ PDF parsed: {metadata['num_pages']} pages")
        
        except Exception as e:
            os.remove(file_path)
            return jsonify({
                "success": False,
                "error": f"Failed to read PDF: {str(e)}"
            }), 400
        
        # Extract medical data
        print(f"🤖 Extracting medical data...")
        extraction_result = medical_extractor.extract_medical_data(pdf_text)
        
        if not extraction_result["success"]:
            os.remove(file_path)
            return jsonify({
                "success": False,
                "error": f"Extraction failed: {extraction_result['error']}"
            }), 500
        
        # Validate extracted data
        validation = medical_extractor.validate_extracted_data(
            extraction_result["data"]
        )
        
        print(f"✨ Extraction complete!")
        
        # Clean up - remove uploaded file
        os.remove(file_path)
        
        # Return results
        return jsonify({
            "success": True,
            "file": filename,
            "metadata": metadata,
            "extracted_data": validation["cleaned_data"],
            "data_completeness": round(validation["completeness"], 1),
            "validation_issues": validation["issues"],
            "tokens_used": extraction_result.get("tokens_used", 0)
        }), 200
    
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return jsonify({
            "success": False,
            "error": f"Server error: {str(e)}"
        }), 500


@app.route('/api/schema', methods=['GET'])
def get_schema():
    """Get the medical extraction schema."""
    return jsonify({
        "schema": medical_extractor.MEDICAL_SCHEMA,
        "description": "Fields that will be extracted from medical documents"
    }), 200


@app.route('/api/download-template', methods=['GET'])
def download_template():
    """Return a template of what data will be extracted."""
    template = {
        field: None
        for field in medical_extractor.MEDICAL_SCHEMA.keys()
    }
    return jsonify(template), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({
        "success": False,
        "error": "Endpoint not found"
    }), 404


@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors."""
    return jsonify({
        "success": False,
        "error": "Internal server error"
    }), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    print(f"🚀 Starting Medical PDF Extraction Bot on port {port}")
    print(f"📍 API will be available at http://localhost:{port}")
    app.run(debug=True, port=port)
