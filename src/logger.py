import logging
from datetime import datetime
import os
import json

def setup_logging():
    """Configure comprehensive logging"""
    if not os.path.exists('logs'):
        os.makedirs('logs')

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(f'logs/resume_analyzer_{datetime.now().strftime("%Y%m%d")}.log'),
            logging.StreamHandler()
        ]
    )

def log_analysis_result(filename, result, processing_time):
    """Log analysis results for audit and improvement"""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "filename": filename,
        "skill_count": result.get("count", 0),
        "status": result.get("status", "UNKNOWN"),
        "processing_time": processing_time,
        "valid_file": result.get("status") not in ["INVALID RESUME FILE", "INVALID INPUT FORMAT"]
    }

    with open("logs/analysis_history.json", "a") as log_file:
        log_file.write(json.dumps(log_entry) + "\n")
