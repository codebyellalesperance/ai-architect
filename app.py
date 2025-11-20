from flask import Flask, render_template, request, send_file, jsonify, Response
from fpdf import FPDF
from docx import Document
import io
import os
import json
import time
import uuid
from collections import defaultdict

# Import new Tool Architect
from tool_architect import ToolArchitect
from llm import LLM
from models import Tool

app = Flask(__name__)

# Global store for progress updates (session_id -> list of progress events)
progress_store = defaultdict(list)

# Initialize Tool Architect
def init_architect():
    """Initialize the Tool Architect with LLM. Returns None if no API key."""
    try:
        llm = LLM(model="claude-sonnet-4-20250514", temperature=0.7)
        return ToolArchitect(llm)
    except ValueError:
        # No API key set
        return None

# Load tools from knowledge base
def load_tools():
    """Load tools from the knowledge base JSON."""
    with open('tool_knowledge_base.json', 'r') as f:
        kb = json.load(f)

    tools = []
    # Load all tools
    for slug, tool_data in kb['tools'].items():
        tools.append(Tool(
            name=tool_data['name'],
            slug=slug,
            categories=[tool_data.get('category', 'general')],
            best_for=tool_data['best_for'],
            io=None
        ))
    return tools

# Global state
architect_instance = None
tool_registry = load_tools()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/progress/<session_id>')
def progress_stream(session_id):
    """Server-sent events endpoint for real-time progress updates."""
    def generate():
        last_index = 0
        elapsed_time = 0
        max_timeout = 300  # 5 minutes max (in seconds)
        poll_interval = 0.3  # Poll every 300ms

        # Send initial connection message
        yield f"data: {json.dumps({'stage': 'connected', 'message': 'Connected', 'percent': 0})}\n\n"

        while elapsed_time < max_timeout:
            if session_id in progress_store:
                events = progress_store[session_id]
                # Send any new events
                while last_index < len(events):
                    event = events[last_index]
                    yield f"data: {json.dumps(event)}\n\n"
                    last_index += 1
                    elapsed_time = 0  # Reset timeout on activity

                # Check if complete
                if events and events[-1].get('stage') == 'complete':
                    break

            time.sleep(poll_interval)
            elapsed_time += poll_interval

        # Send timeout message if we exceeded max time
        if elapsed_time >= max_timeout:
            yield f"data: {json.dumps({'stage': 'timeout', 'message': 'Connection timeout', 'percent': 0})}\n\n"

    response = Response(generate(), mimetype='text/event-stream')
    response.headers['Cache-Control'] = 'no-cache'
    response.headers['X-Accel-Buffering'] = 'no'
    return response

@app.route('/generate', methods=['POST'])
def generate():
    global architect_instance

    idea = request.form.get('idea')
    session_id = request.form.get('session_id')

    # Check if API key is set
    if architect_instance is None:
        architect_instance = init_architect()

    if architect_instance is None:
        return jsonify({
            'error': 'API key not configured',
            'message': 'Please set ANTHROPIC_API_KEY environment variable',
            'instructions': 'export ANTHROPIC_API_KEY=your-key-here'
        }), 400

    try:
        # Create progress callback
        def progress_callback(stage, message, percent):
            if session_id:
                progress_store[session_id].append({
                    'stage': stage,
                    'message': message,
                    'percent': percent,
                    'timestamp': time.time()
                })

        # Generate roadmap using new Tool Architect
        roadmap = architect_instance.generate_roadmap(idea, tool_registry, progress_callback)
        data = architect_instance.roadmap_to_json(roadmap)

        # Clean up progress data after completion
        if session_id and session_id in progress_store:
            del progress_store[session_id]

        return jsonify(data)
    except Exception as e:
        # Clean up on error
        if session_id and session_id in progress_store:
            del progress_store[session_id]

        return jsonify({
            'error': 'Generation failed',
            'message': str(e)
        }), 500

@app.route('/export/pdf', methods=['POST'])
def export_pdf():
    global architect_instance
    idea = request.form.get('idea')

    if architect_instance is None:
        architect_instance = init_architect()

    if architect_instance is None:
        return jsonify({'error': 'API key not configured'}), 400

    try:
        roadmap = architect_instance.generate_roadmap(idea, tool_registry)
        data = architect_instance.roadmap_to_json(roadmap)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # Title
    pdf.set_font("Arial", 'B', 16)
    pdf.multi_cell(0, 10, f"AI Roadmap: {data['project_profile']['idea_summary']}")
    pdf.ln(5)

    # Project Profile
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(0, 10, "Project Profile:", ln=True)
    pdf.set_font("Arial", '', 11)
    pdf.multi_cell(0, 5, f"Type: {data['project_profile']['project_type']}")
    pdf.multi_cell(0, 5, f"Domain: {data['project_profile']['domain']}")
    pdf.multi_cell(0, 5, f"Target User: {data['project_profile']['target_user']}")
    pdf.multi_cell(0, 5, f"Goal: {data['project_profile']['primary_goal']}")
    pdf.ln(10)

    # Phases
    for phase in data['phases']:
        pdf.set_font("Arial", 'B', 14)
        pdf.multi_cell(0, 10, f"{phase['id']}: {phase['name']} [{phase['phase_type']}]")
        pdf.set_font("Arial", 'I', 11)
        pdf.multi_cell(0, 5, f"Goal: {phase['goal']}")
        pdf.ln(5)

        # Tasks
        for task in phase['tasks']:
            pdf.set_font("Arial", 'B', 12)
            pdf.multi_cell(0, 7, f"{task['id']}: {task['description']}")
            pdf.set_font("Arial", '', 10)
            pdf.multi_cell(0, 5, f"Outcome: {task['outcome']}")
            pdf.ln(3)

            # Tools
            for tool in task['tools']:
                pdf.set_font("Arial", 'B', 11)
                pdf.multi_cell(0, 5, f"Tool: {tool['tool_slug']} (confidence: {tool['confidence']:.2f})")
                pdf.set_font("Arial", '', 10)
                pdf.multi_cell(0, 5, f"Why: {tool['fit_reason']}")
                pdf.set_font("Courier", '', 9)
                pdf.multi_cell(0, 4, tool['best_prompt'][:500] + "...")  # Truncate for PDF
                pdf.ln(5)
        pdf.ln(5)

    output = io.BytesIO()
    pdf.output(output)
    output.seek(0)

    return send_file(output, as_attachment=True, download_name=f"roadmap_{idea[:10]}.pdf", mimetype='application/pdf')

@app.route('/export/json', methods=['POST'])
def export_json():
    """Export roadmap as JSON file."""
    global architect_instance
    idea = request.form.get('idea')

    if architect_instance is None:
        architect_instance = init_architect()

    if architect_instance is None:
        return jsonify({'error': 'API key not configured'}), 400

    try:
        roadmap = architect_instance.generate_roadmap(idea, tool_registry)
        data = architect_instance.roadmap_to_json(roadmap)

        output = io.BytesIO(json.dumps(data, indent=2).encode('utf-8'))
        output.seek(0)

        return send_file(output, as_attachment=True, download_name=f"roadmap_{idea[:10]}.json", mimetype='application/json')
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Port 5000 is often blocked by AirPlay on macOS. Using 8080.
    app.run(debug=True, host='0.0.0.0', port=8080)
