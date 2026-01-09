"""
Symmetry Detection Module for Kolam Analysis
Detects symmetry axes and types in Kolam patterns
"""

import cv2
import numpy as np


def detect_vertical_symmetry(image, threshold=0.8):
    """
    Detect vertical axis of symmetry
    
    Args:
        image (np.ndarray): Input grayscale image
        threshold (float): Minimum correlation to consider as symmetric
    
    Returns:
        tuple: (is_symmetric, axis_x, correlation)
    """
    height, width = image.shape
    max_correlation = 0
    best_axis = -1
    
    # Try each vertical axis
    for axis in range(width // 4, 3 * width // 4):
        # Flip left half and compare with right half
        left = image[:, :axis]
        right = image[:, axis:]
        
        # Ensure same size for comparison
        min_width = min(left.shape[1], right.shape[1])
        left = left[:, :min_width]
        right = right[:, :min_width]
        
        # Flip right horizontally for comparison
        right_flipped = cv2.flip(right, 1)
        
        # Calculate correlation
        correlation = cv2.matchTemplate(left, right_flipped, cv2.TM_CCORR_NORMED)
        if correlation.size > 0:
            corr_value = np.max(correlation)
            if corr_value > max_correlation:
                max_correlation = corr_value
                best_axis = axis
    
    is_symmetric = max_correlation >= threshold
    return is_symmetric, best_axis, max_correlation


def detect_horizontal_symmetry(image, threshold=0.8):
    """
    Detect horizontal axis of symmetry
    
    Args:
        image (np.ndarray): Input grayscale image
        threshold (float): Minimum correlation to consider as symmetric
    
    Returns:
        tuple: (is_symmetric, axis_y, correlation)
    """
    height, width = image.shape
    max_correlation = 0
    best_axis = -1
    
    # Try each horizontal axis
    for axis in range(height // 4, 3 * height // 4):
        # Split top and bottom
        top = image[:axis, :]
        bottom = image[axis:, :]
        
        # Ensure same size for comparison
        min_height = min(top.shape[0], bottom.shape[0])
        top = top[-min_height:, :]
        bottom = bottom[:min_height, :]
        
        # Flip bottom vertically for comparison
        bottom_flipped = cv2.flip(bottom, 0)
        
        # Calculate correlation
        correlation = cv2.matchTemplate(top, bottom_flipped, cv2.TM_CCORR_NORMED)
        if correlation.size > 0:
            corr_value = np.max(correlation)
            if corr_value > max_correlation:
                max_correlation = corr_value
                best_axis = axis
    
    is_symmetric = max_correlation >= threshold
    return is_symmetric, best_axis, max_correlation


def detect_radial_symmetry(image, center=None, num_rotations=4):
    """
    Detect radial symmetry (rotational symmetry)
    
    Args:
        image (np.ndarray): Input grayscale image
        center (tuple): Center point for rotation (default: image center)
        num_rotations (int): Number of rotation axes to check
    
    Returns:
        tuple: (is_symmetric, rotation_count, correlation)
    """
    if center is None:
        center = (image.shape[1] // 2, image.shape[0] // 2)
    
    height, width = image.shape
    max_correlation = 0
    best_rotation = 0
    
    # Try different rotation angles
    angle_step = 360 / num_rotations
    
    for i in range(1, num_rotations):
        angle = i * angle_step
        
        # Create rotation matrix
        rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
        
        # Apply rotation
        rotated = cv2.warpAffine(image, rotation_matrix, (width, height))
        
        # Calculate correlation between original and rotated
        correlation = cv2.matchTemplate(image, rotated, cv2.TM_CCORR_NORMED)
        if correlation.size > 0:
            corr_value = np.max(correlation)
            if corr_value > max_correlation:
                max_correlation = corr_value
                best_rotation = angle
    
    is_symmetric = max_correlation > 0.7
    return is_symmetric, best_rotation, max_correlation


def analyze_symmetry(image):
    """
    Analyze all types of symmetry in the Kolam pattern
    
    Args:
        image (np.ndarray): Input grayscale image
    
    Returns:
        dict: Symmetry analysis results
    """
    v_sym, v_axis, v_corr = detect_vertical_symmetry(image)
    h_sym, h_axis, h_corr = detect_horizontal_symmetry(image)
    r_sym, r_angle, r_corr = detect_radial_symmetry(image)
    
    # Determine primary symmetry type
    symmetry_types = []
    if v_sym:
        symmetry_types.append("vertical")
    if h_sym:
        symmetry_types.append("horizontal")
    if r_sym:
        symmetry_types.append("radial")
    
    if not symmetry_types:
        symmetry_types.append("none")
    
    return {
        "symmetry_types": symmetry_types,
        "vertical": {
            "detected": v_sym,
            "axis_x": int(v_axis) if v_axis >= 0 else None,
            "correlation": float(v_corr)
        },
        "horizontal": {
            "detected": h_sym,
            "axis_y": int(h_axis) if h_axis >= 0 else None,
            "correlation": float(h_corr)
        },
        "radial": {
            "detected": r_sym,
            "rotation_angle": float(r_angle),
            "correlation": float(r_corr)
        }
    }
