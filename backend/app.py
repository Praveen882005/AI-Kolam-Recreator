"""
Flask Backend for Kolam Analysis and Generation
Handles image upload, analysis, and Kolam generation
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import os
import numpy as np
from datetime import datetime
import io
import json
import cv2

from kolam_analysis import (
    preprocess_kolam_image,
    detect_dots_blob,
    cluster_dots_into_grid,
    extract_dot_matrix,
    analyze_symmetry,
    detect_contours,
    analyze_loops_and_curves,
    KolamGenerator
)

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'bmp'}

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Store analysis results in memory (for production, use database)
analysis_cache = {}


def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Kolam API is running'})


@app.route('/upload', methods=['POST'])
def upload_image():
    """
    Upload Kolam image
    
    Returns:
        JSON with image_id and metadata
    """
    try:
        # Check if image is provided
        if 'image' not in request.files:
            return jsonify({'error': 'No image provided'}), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
        
        # Generate unique filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        image_id = f"kolam_{timestamp}"
        filename = f"{image_id}.png"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        # Save image
        file.save(filepath)
        
        return jsonify({
            'image_id': image_id,
            'filename': filename,
            'upload_time': timestamp,
            'message': 'Image uploaded successfully'
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/analyze', methods=['POST'])
def analyze_image():
    """
    Analyze Kolam image to extract design principles
    
    Request JSON:
        {
            "image_id": "kolam_20240109_120000"
        }
    
    Returns:
        JSON with analysis results
    """
    try:
        data = request.get_json()
        image_id = data.get('image_id')
        
        if not image_id:
            return jsonify({'error': 'image_id is required'}), 400
        
        # Load image
        filepath = os.path.join(UPLOAD_FOLDER, f"{image_id}.png")
        if not os.path.exists(filepath):
            return jsonify({'error': 'Image not found'}), 404
        
        # Preprocess image
        original, grayscale, normalized, edges = preprocess_kolam_image(filepath)
        
        # Detect dots
        dots = detect_dots_blob(normalized, min_area=20, max_area=500)
        
        if not dots:
            return jsonify({'error': 'No dots detected in image'}), 422
        
        # Cluster dots into grid
        grid_dots, grid_size = cluster_dots_into_grid(dots)
        
        # Extract dot matrix
        dot_matrix = extract_dot_matrix(grid_dots, grid_size)
        
        # Analyze symmetry
        symmetry_analysis = analyze_symmetry(normalized)
        
        # Detect contours for loops and curves
        contours = detect_contours(edges)
        loops_analysis = analyze_loops_and_curves(normalized, contours)
        
        # Compile results
        analysis_results = {
            'image_id': image_id,
            'grid_size': {
                'rows': int(grid_size[0]),
                'cols': int(grid_size[1])
            },
            'dot_count': len(dots),
            'design_principles': {
                'dot_grid_size': f"{grid_size[0]}x{grid_size[1]}",
                'symmetry': symmetry_analysis['symmetry_types'],
                'symmetry_details': symmetry_analysis,
                'loops': loops_analysis['num_loops'],
                'curves': loops_analysis['num_curves'],
                'intersections': loops_analysis['num_intersections'],
                'crossings': loops_analysis['num_crossings']
            },
            'visualization': {
                'dots': [{'x': int(d[0]), 'y': int(d[1])} for d in dots],
                'intersections': loops_analysis['intersections']
            }
        }
        
        # Cache results
        analysis_cache[image_id] = {
            'analysis': analysis_results,
            'dot_matrix': dot_matrix.tolist(),
            'grid_size': grid_size
        }
        
        return jsonify(analysis_results), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/generate', methods=['POST'])
def generate_kolam():
    """
    Generate Kolam based on design principles
    
    Request JSON:
        {
            "grid_size": {"rows": 7, "cols": 7},
            "symmetry": "vertical",
            "dot_matrix": [[1,1,1,...], ...],  (optional)
            "output_format": "svg" or "png"  (default: "svg")
        }
    
    Returns:
        SVG or PNG image
    """
    try:
        data = request.get_json()
        
        grid_size = data.get('grid_size', {'rows': 7, 'cols': 7})
        symmetry = data.get('symmetry', 'vertical')
        output_format = data.get('output_format', 'svg')
        dot_matrix_input = data.get('dot_matrix')
        
        # Convert grid size
        grid_size = (int(grid_size.get('rows', 7)), int(grid_size.get('cols', 7)))
        
        # Create Kolam generator
        generator = KolamGenerator(grid_size, dot_spacing=40)
        
        # Convert input matrix if provided
        if dot_matrix_input:
            dot_matrix = np.array(dot_matrix_input, dtype=int)
        else:
            dot_matrix = None
        
        if output_format.lower() == 'svg':
            # Generate SVG
            svg_content = generator.to_svg(dot_matrix, symmetry)
            
            return app.response_class(
                response=svg_content,
                status=200,
                mimetype='image/svg+xml'
            )
        
        else:  # PNG format
            # Generate PIL image
            img = generator.generate_symmetric_kolam(dot_matrix, symmetry)
            
            # Convert to bytes
            img_io = io.BytesIO()
            img.save(img_io, 'PNG')
            img_io.seek(0)
            
            return send_file(
                img_io,
                mimetype='image/png',
                as_attachment=True,
                download_name='kolam_generated.png'
            )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/regenerate', methods=['POST'])
def regenerate_from_analysis():
    """
    Regenerate Kolam from previously analyzed image
    
    Request JSON:
        {
            "image_id": "kolam_20240109_120000",
            "symmetry": "vertical",
            "output_format": "svg"
        }
    
    Returns:
        Generated Kolam (SVG or PNG)
    """
    try:
        data = request.get_json()
        image_id = data.get('image_id')
        symmetry = data.get('symmetry', 'vertical')
        output_format = data.get('output_format', 'svg')
        
        if image_id not in analysis_cache:
            return jsonify({'error': 'Analysis not found for this image_id'}), 404
        
        # Get cached analysis
        cached = analysis_cache[image_id]
        grid_size = cached['grid_size']
        dot_matrix = np.array(cached['dot_matrix'], dtype=int)
        
        # Generate Kolam
        generator = KolamGenerator(grid_size, dot_spacing=40)
        
        if output_format.lower() == 'svg':
            svg_content = generator.to_svg(dot_matrix, symmetry)
            return app.response_class(
                response=svg_content,
                status=200,
                mimetype='image/svg+xml'
            )
        else:
            img = generator.generate_symmetric_kolam(dot_matrix, symmetry)
            img_io = io.BytesIO()
            img.save(img_io, 'PNG')
            img_io.seek(0)
            
            return send_file(
                img_io,
                mimetype='image/png',
                as_attachment=True,
                download_name='kolam_generated.png'
            )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/generate-from-dots', methods=['POST'])
def generate_from_dot_count():
    """
    Generate Kolam from dot count (bonus feature)
    
    Request JSON:
        {
            "dot_count": 25,
            "symmetry": "vertical"
        }
    
    Returns:
        Generated Kolam SVG
    """
    try:
        data = request.get_json()
        dot_count = int(data.get('dot_count', 25))
        symmetry = data.get('symmetry', 'vertical')
        
        # Estimate grid size from dot count
        grid_size = int(np.sqrt(dot_count))
        grid_size = (grid_size, grid_size)
        
        # Create full grid
        dot_matrix = np.ones(grid_size, dtype=int)
        
        # Generate Kolam
        generator = KolamGenerator(grid_size, dot_spacing=40)
        svg_content = generator.to_svg(dot_matrix, symmetry)
        
        return app.response_class(
            response=svg_content,
            status=200,
            mimetype='image/svg+xml'
        )
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/preview/<image_id>', methods=['GET'])
def preview_uploaded_image(image_id):
    """
    Get preview of uploaded image
    
    Args:
        image_id: ID of uploaded image
    
    Returns:
        Image file
    """
    try:
        filepath = os.path.join(UPLOAD_FOLDER, f"{image_id}.png")
        if not os.path.exists(filepath):
            return jsonify({'error': 'Image not found'}), 404
        
        return send_file(filepath, mimetype='image/png')
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
