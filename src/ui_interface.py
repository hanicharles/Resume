import gradio as gr
import time
import pandas as pd
from src.file_handler import validate_file_format, check_file_empty, check_file_readable
from src.analyzer import extract_skills_from_file, determine_eligibility, validate_skills, categorize_skills, generate_report
from src.logger import log_analysis_result

def analyze_resume(file_obj, strict_mode, show_skills):
    """
    Main analysis function connected to UI
    """
    start_time = time.time()

    if file_obj is None:
        return "No file uploaded", None, None

    # Handle both string path (new gradio) and file object (old gradio)
    if isinstance(file_obj, str):
        file_path = file_obj
    elif hasattr(file_obj, 'name'):
        file_path = file_obj.name
    else:
        return "Error: Unsupported file input type", None, None

    # Validation
    if not validate_file_format(file_path):
        return "Error: Invalid file format. Please upload a .txt file.", None, None
    if check_file_empty(file_path):
        return "Error: File is empty.", None, None
    if not check_file_readable(file_path):
        return "Error: File is not readable.", None, None

    # Processing
    raw_skills = extract_skills_from_file(file_path)

    if strict_mode:
        skills = validate_skills(raw_skills)
    else:
        skills = raw_skills

    eligibility_result = determine_eligibility(skills)

    # Categorize skills for dataframe
    categories = categorize_skills(skills)

    # Prepare DataFrame
    flat_skills = []
    # If skills is None (error), handle it
    if skills is not None:
        for cat, skill_list in categories.items():
            for skill in skill_list:
                flat_skills.append({"Skill": skill, "Category": cat})

        # Check if we missed any (should cover via Uncategorized but good to be safe)
        existing_skills = [item["Skill"] for item in flat_skills]
        for skill in skills:
            if skill not in existing_skills:
                 flat_skills.append({"Skill": skill, "Category": "Uncategorized"})

    df = pd.DataFrame(flat_skills)

    # Logging
    processing_time = time.time() - start_time
    log_analysis_result(file_path, eligibility_result, processing_time)

    # Generate Text Report
    report = generate_report(eligibility_result)

    # Statistics for JSON output
    stats = {
        "status": eligibility_result["status"],
        "skill_count": eligibility_result["count"],
        "processing_time": f"{processing_time:.4f}s",
        "category_breakdown": {k: len(v) for k, v in categories.items()}
    }

    return report, df, stats


def create_enhanced_interface():
    with gr.Blocks(title="Smart Resume Analyzer", theme="soft") as interface:
        gr.Markdown("# 📄 Smart Resume Eligibility Analyzer")

        with gr.Row():
            with gr.Column():
                # File upload with restrictions
                file_input = gr.File(
                    label="Upload Resume (.txt only)",
                    file_types=[".txt"],
                    file_count="single"
                )

                # Additional options
                with gr.Row():
                    strict_mode = gr.Checkbox(label="Strict Mode (validate skills)", value=True)
                    show_skills = gr.Checkbox(label="Show extracted skills", value=True)

                # Process button
                process_btn = gr.Button("Analyze Resume", variant="primary")

            with gr.Column():
                eligibility_output = gr.Textbox(
                    label="Analysis Result",
                    placeholder="Results will appear here...",
                    lines=10
                )

        # Enhanced output
        with gr.Accordion("Detailed Analysis", open=True):
            with gr.Row():
                skills_display = gr.Dataframe(
                    label="Extracted Skills",
                    headers=["Skill", "Category"],
                    interactive=False
                )

                stats_display = gr.JSON(
                    label="Statistics"
                )

        # Event wiring
        process_btn.click(
            fn=analyze_resume,
            inputs=[file_input, strict_mode, show_skills],
            outputs=[eligibility_output, skills_display, stats_display]
        )

        return interface
