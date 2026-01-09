"""
Kolam Generator - Test Script
Run this to test the backend functionality
"""

import sys
import os
import numpy as np
from PIL import Image

# Add backend to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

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


def create_sample_kolam():
    """
    Create a sample Kolam image for testing
    """
    print("Creating sample Kolam image...")
    
    # Create a simple symmetric Kolam pattern
    size = 400
    image = Image.new('RGB', (size, size), color='white')
    pixels = image.load()
    
    # Draw dots in a grid
    dot_spacing = 50
    dot_size = 5
    
    for row in range(3, size, dot_spacing):
        for col in range(3, size, dot_spacing):
            # Draw dot
            for dy in range(-dot_size, dot_size + 1):
                for dx in range(-dot_size, dot_size + 1):
                    if dx*dx + dy*dy <= dot_size*dot_size:
                        if 0 <= col + dx < size and 0 <= row + dy < size:
                            pixels[col + dx, row + dy] = (0, 0, 0)
    
    # Save sample image
    sample_path = 'sample_kolam.png'
    image.save(sample_path)
    print(f"✓ Sample Kolam created: {sample_path}")
    
    return sample_path


def test_image_processing(image_path):
    """
    Test image preprocessing
    """
    print("\n" + "="*50)
    print("TEST 1: Image Preprocessing")
    print("="*50)
    
    try:
        original, grayscale, normalized, edges = preprocess_kolam_image(image_path)
        print("✓ Image loaded and preprocessed successfully")
        print(f"  Original shape: {original.shape}")
        print(f"  Grayscale shape: {grayscale.shape}")
        print(f"  Normalized shape: {normalized.shape}")
        print(f"  Edges shape: {edges.shape}")
        return normalized, edges
    except Exception as e:
        print(f"✗ Error: {e}")
        return None, None


def test_dot_detection(normalized_image):
    """
    Test dot detection
    """
    print("\n" + "="*50)
    print("TEST 2: Dot Detection")
    print("="*50)
    
    try:
        dots = detect_dots_blob(normalized_image, min_area=20, max_area=500)
        print(f"✓ Detected {len(dots)} dots")
        
        if dots:
            print(f"  Sample dot positions: {dots[:5]}")
            
            # Cluster into grid
            grid_dots, grid_size = cluster_dots_into_grid(dots)
            print(f"✓ Clustered into {grid_size[0]}x{grid_size[1]} grid")
            
            # Extract dot matrix
            dot_matrix = extract_dot_matrix(grid_dots, grid_size)
            print(f"✓ Extracted dot matrix (1 = dot present):")
            print(dot_matrix.astype(int))
            
            return dot_matrix, grid_size
        else:
            print("✗ No dots detected")
            return None, None
    except Exception as e:
        print(f"✗ Error: {e}")
        return None, None


def test_symmetry_analysis(normalized_image):
    """
    Test symmetry detection
    """
    print("\n" + "="*50)
    print("TEST 3: Symmetry Analysis")
    print("="*50)
    
    try:
        symmetry = analyze_symmetry(normalized_image)
        print(f"✓ Symmetry types detected: {symmetry['symmetry_types']}")
        
        if symmetry['vertical']['detected']:
            print(f"  - Vertical axis at x={symmetry['vertical']['axis_x']}, "
                  f"correlation={symmetry['vertical']['correlation']:.2f}")
        
        if symmetry['horizontal']['detected']:
            print(f"  - Horizontal axis at y={symmetry['horizontal']['axis_y']}, "
                  f"correlation={symmetry['horizontal']['correlation']:.2f}")
        
        if symmetry['radial']['detected']:
            print(f"  - Radial rotation at {symmetry['radial']['rotation_angle']:.1f}°, "
                  f"correlation={symmetry['radial']['correlation']:.2f}")
        
        return symmetry
    except Exception as e:
        print(f"✗ Error: {e}")
        return None


def test_loop_detection(normalized_image, edges):
    """
    Test loop and curve detection
    """
    print("\n" + "="*50)
    print("TEST 4: Loop & Curve Detection")
    print("="*50)
    
    try:
        contours = detect_contours(edges)
        print(f"✓ Detected {len(contours)} contours")
        
        loops_info = analyze_loops_and_curves(normalized_image, contours)
        print(f"✓ Analysis results:")
        print(f"  - Loops: {loops_info['num_loops']}")
        print(f"  - Curves: {loops_info['num_curves']}")
        print(f"  - Intersections: {loops_info['num_intersections']}")
        print(f"  - Crossings: {loops_info['num_crossings']}")
        
        return loops_info
    except Exception as e:
        print(f"✗ Error: {e}")
        return None


def test_kolam_generation(grid_size, dot_matrix):
    """
    Test Kolam generation
    """
    print("\n" + "="*50)
    print("TEST 5: Kolam Generation")
    print("="*50)
    
    try:
        if dot_matrix is None or grid_size is None:
            print("✗ No dot matrix available for generation")
            return
        
        generator = KolamGenerator(grid_size, dot_spacing=40)
        
        # Generate basic Kolam
        img_basic = generator.generate_basic_kolam(dot_matrix)
        img_basic.save('generated_kolam_basic.png')
        print("✓ Generated basic Kolam: generated_kolam_basic.png")
        
        # Generate curved Kolam
        img_curved = generator.generate_curved_kolam(dot_matrix)
        img_curved.save('generated_kolam_curved.png')
        print("✓ Generated curved Kolam: generated_kolam_curved.png")
        
        # Generate symmetric Kolam
        for symmetry in ['vertical', 'horizontal', 'radial']:
            img_sym = generator.generate_symmetric_kolam(dot_matrix, symmetry)
            filename = f'generated_kolam_{symmetry}.png'
            img_sym.save(filename)
            print(f"✓ Generated {symmetry} symmetric Kolam: {filename}")
        
        # Generate SVG
        svg = generator.to_svg(dot_matrix, 'vertical')
        with open('generated_kolam.svg', 'w') as f:
            f.write(svg)
        print("✓ Generated SVG: generated_kolam.svg")
        
    except Exception as e:
        print(f"✗ Error: {e}")


def main():
    """
    Run all tests
    """
    print("\n" + "="*50)
    print("KOLAM AI GENERATOR - BACKEND TEST")
    print("="*50 + "\n")
    
    # Create sample image
    image_path = create_sample_kolam()
    
    # Run tests
    normalized, edges = test_image_processing(image_path)
    
    if normalized is not None:
        dot_matrix, grid_size = test_dot_detection(normalized)
        symmetry = test_symmetry_analysis(normalized)
        loops_info = test_loop_detection(normalized, edges)
        
        if dot_matrix is not None:
            test_kolam_generation(grid_size, dot_matrix)
    
    print("\n" + "="*50)
    print("ALL TESTS COMPLETED!")
    print("="*50 + "\n")
    print("Generated files:")
    print("  - sample_kolam.png (input)")
    print("  - generated_kolam_basic.png")
    print("  - generated_kolam_curved.png")
    print("  - generated_kolam_vertical.png")
    print("  - generated_kolam_horizontal.png")
    print("  - generated_kolam_radial.png")
    print("  - generated_kolam.svg")


if __name__ == '__main__':
    main()
