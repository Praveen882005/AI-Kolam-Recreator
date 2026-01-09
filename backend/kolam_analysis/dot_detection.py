"""
Dot Detection Module for Kolam Analysis
Detects the grid of dots in the Kolam image
"""

import cv2
import numpy as np


def detect_dots_blob(image, min_area=20, max_area=500):
    """
    Detect dots using blob detection
    
    Args:
        image (np.ndarray): Input grayscale image
        min_area (int): Minimum dot area in pixels
        max_area (int): Maximum dot area in pixels
    
    Returns:
        list: List of dot centers [(x, y), ...]
    """
    # Invert image (dots are darker in Kolam)
    inverted = cv2.bitwise_not(image)
    
    # Set up SimpleBlobDetector parameters
    params = cv2.SimpleBlobDetector_Params()
    
    # Filter by area
    params.filterByArea = True
    params.minArea = min_area
    params.maxArea = max_area
    
    # Filter by color (darker blobs)
    params.filterByColor = False
    
    # Filter by circularity
    params.filterByCircularity = True
    params.minCircularity = 0.5
    
    # Filter by convexity
    params.filterByConvexity = True
    params.minConvexity = 0.7
    
    # Create detector and find blobs
    detector = cv2.SimpleBlobDetector_create(params)
    keypoints = detector.detect(inverted)
    
    # Extract dot centers
    dots = [(int(kp.pt[0]), int(kp.pt[1])) for kp in keypoints]
    
    return dots


def cluster_dots_into_grid(dots, tolerance=10):
    """
    Cluster detected dots into a grid pattern
    
    Args:
        dots (list): List of dot coordinates [(x, y), ...]
        tolerance (int): Pixel tolerance for grouping
    
    Returns:
        tuple: (grid_dots, grid_size)
            - grid_dots: 2D array of dot positions
            - grid_size: (rows, cols) of the grid
    """
    if not dots:
        return np.array([]), (0, 0)
    
    dots = np.array(dots)
    
    # Sort dots and cluster by proximity
    sorted_dots = dots[np.argsort(dots[:, 1])]  # Sort by y coordinate
    
    # Group dots into rows
    rows = []
    current_row = [sorted_dots[0]]
    
    for dot in sorted_dots[1:]:
        if abs(dot[1] - current_row[-1][1]) <= tolerance:
            current_row.append(dot)
        else:
            rows.append(np.array(current_row))
            current_row = [dot]
    
    if current_row:
        rows.append(np.array(current_row))
    
    # Sort each row by x coordinate
    for row in rows:
        row.sort(axis=0)
    
    grid_height = len(rows)
    grid_width = max(len(row) for row in rows) if rows else 0
    
    return rows, (grid_height, grid_width)


def estimate_dot_spacing(dots):
    """
    Estimate average spacing between dots
    
    Args:
        dots (list): List of dot coordinates
    
    Returns:
        tuple: (avg_x_spacing, avg_y_spacing)
    """
    if len(dots) < 2:
        return 0, 0
    
    dots = np.array(dots)
    
    # Calculate distances
    x_distances = []
    y_distances = []
    
    for i in range(len(dots) - 1):
        dx = abs(dots[i + 1][0] - dots[i][0])
        dy = abs(dots[i + 1][1] - dots[i][1])
        
        if dx > 0:
            x_distances.append(dx)
        if dy > 0:
            y_distances.append(dy)
    
    avg_x = np.mean(x_distances) if x_distances else 0
    avg_y = np.mean(y_distances) if y_distances else 0
    
    return avg_x, avg_y


def extract_dot_matrix(dots, grid_size):
    """
    Extract binary dot matrix (1 = dot present, 0 = no dot)
    
    Args:
        dots (list): List of dot coordinates
        grid_size (tuple): (rows, cols) of grid
    
    Returns:
        np.ndarray: Binary matrix representing dot positions
    """
    matrix = np.zeros(grid_size, dtype=int)
    
    for row_idx, row in enumerate(dots):
        for col_idx, dot in enumerate(row):
            if col_idx < grid_size[1]:
                matrix[row_idx, col_idx] = 1
    
    return matrix
