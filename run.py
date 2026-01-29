import os
import logging
from src.config import Config
from src.ui_interface import create_enhanced_interface
from src.logger import setup_logging

def main():
    # Setup logging
    setup_logging()

    # Load config
    config = Config()

    # Create and launch UI
    interface = create_enhanced_interface()
    interface.launch(server_name="0.0.0.0", server_port=7860)

if __name__ == "__main__":
    main()
