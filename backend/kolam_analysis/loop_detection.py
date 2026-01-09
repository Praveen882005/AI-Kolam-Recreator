"""
Loop and Curve Detection Module for Kolam Analysis
Detects loops, curves, and their intersections
"""

import cv2
import numpy as np
from scipy import ndimage


def detect_contours(image):
    """
    Detect contours (loops and curves) in the image
    
    Args:
        image (np.ndarray): Input binary/edge image
    
    Returns:
        list: List of contours detected
    """
    # Apply morphological operations to enhance contours
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    image = cv2.morphologyEx(image, cv2.MORPH_CLOSE, kernel, iterations=1)
    image = cv2.morphologyEx(image, cv2.MORPH_OPEN, kernel, iterations=1)
    
    # Find contours
    contours, _ = cv2.findContours(image, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    return contours


def filter_contours_by_area(contours, min_area=100, max_area=50000):
    """
    Filter contours by area to remove noise
    
    Args:
        contours (list): List of contours
        min_area (float): Minimum contour area
        max_area (float): Maximum contour area
    
    Returns:
        list: Filtered contours
    """
    filtered = []
    
    for contour in contours:
        area = cv2.contourArea(contour)
        if min_area <= area <= max_area:
            filtered.append(contour)
    
    return filtered


def classify_loops(contours):
    """
    Classify contours as loops or curves based on closure
    
    Args:
        contours (list): List of contours
    
    Returns:
        tuple: (loops, curves)
    """
    loops = []
    curves = []
    
    for contour in contours:
        # Check if contour is closed (approximate)
        # Closed contours have circularity close to 1
        area = cv2.contourArea(contour)
        perimeter = cv2.arcLength(contour, True)
        
        if perimeter == 0:
            continue
        
        circularity = 4 * np.pi * area / (perimeter ** 2)
        
        # Circularity > 0.6 indicates a closed loop
        if circularity > 0.6:
            loops.append(contour)
        else:
            curves.append(contour)
    
    return loops, curves


def detect_curve_intersections(image, curves, threshold=127):
    """
    Detect intersection points of curves
    
    Args:
        image (np.ndarray): Input image
        curves (list): List of curve contours
        threshold (int): Intensity threshold for intersection detection
    
    Returns:
        list: List of intersection points [(x, y), ...]
    """
    # Create an image with curve drawings
    curve_image = np.zeros_like(image)
    cv2.drawContours(curve_image, curves, -1, 255, 2)
    
    # Apply morphological operations to find intersections
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    intersections = cv2.morphologyEx(curve_image, cv2.MORPH_TOPHAT, kernel)
    
    # Find intersection points
    intersection_points = np.where(intersections > threshold)
    
    # Convert to coordinate list and cluster nearby points
    points = list(zip(intersection_points[1], intersection_points[0]))
    
    # Cluster nearby points
    if points:
        points = np.array(points)
        clustering = cluster_points(points, tolerance=5)
        intersection_points = [tuple(np.mean(cluster, axis=0).astype(int)) for cluster in clustering]
    else:
        intersection_points = []
    
    return intersection_points


def cluster_points(points, tolerance=5):
    """
    Cluster nearby points together
    
    Args:
        points (np.ndarray): Array of points [(x, y), ...]
        tolerance (int): Distance tolerance for clustering
    
    Returns:
        list: List of point clusters
    """
    if len(points) == 0:
        return []
    
    clusters = []
    used = set()
    
    for i, point in enumerate(points):
        if i in used:
            continue
        
        cluster = [point]
        used.add(i)
        
        for j in range(i + 1, len(points)):
            if j in used:
                continue
            
            distance = np.linalg.norm(point - points[j])
            if distance <= tolerance:
                cluster.append(points[j])
                used.add(j)
        
        clusters.append(cluster)
    
    return clusters


def count_loop_crossings(image, loops):
    """
    Count the number of times loops cross each other
    
    Args:
        image (np.ndarray): Input image
        loops (list): List of loop contours
    
    Returns:
        int: Number of loop crossings
    """
    if len(loops) < 2:
        return 0
    
    # Draw all loops on separate images
    loop_images = []
    for loop in loops:
        loop_img = np.zeros_like(image)
        cv2.drawContours(loop_img, [loop], 0, 255, 2)
        loop_images.append(loop_img)
    
    # Count overlapping regions
    crossing_count = 0
    for i in range(len(loop_images)):
        for j in range(i + 1, len(loop_images)):
            # Find overlap
            overlap = cv2.bitwise_and(loop_images[i], loop_images[j])
            crossing_pixels = np.count_nonzero(overlap)
            
            # If there's significant overlap, it's a crossing
            if crossing_pixels > 10:
                crossing_count += 1
    
    return crossing_count


def analyze_loops_and_curves(image, contours):
    """
    Comprehensive analysis of loops and curves
    
    Args:
        image (np.ndarray): Input grayscale image
        contours (list): Detected contours
    
    Returns:
        dict: Analysis results
    """
    # Filter contours
    contours = filter_contours_by_area(contours)
    
    # Classify
    loops, curves = classify_loops(contours)
    
    # Detect intersections
    intersections = detect_curve_intersections(image, curves)
    
    # Count crossings
    crossings = count_loop_crossings(image, loops)
    
    return {
        "num_loops": len(loops),
        "num_curves": len(curves),
        "num_intersections": len(intersections),
        "intersections": [{"x": int(p[0]), "y": int(p[1])} for p in intersections],
        "num_crossings": crossings,
        "total_contours": len(contours)
    }
