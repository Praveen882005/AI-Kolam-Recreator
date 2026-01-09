"""
Image Preprocessing Module for Kolam Analysis
Handles image loading, conversion, and normalization
"""

import cv2
import numpy as np
from PIL import Image


def load_image(image_path):
    """
    Load image from file path
    
    Args:
        image_path (str): Path to image file
    
    Returns:
        np.ndarray: Image array (BGR format)
    """
    image = cv2.imread(image_path)
    if image is None:
        raise ValueError(f"Failed to load image from {image_path}")
    return image


def convert_to_grayscale(image):
    """
    Convert BGR image to grayscale
    
    Args:
        image (np.ndarray): Input image (BGR)
    
    Returns:
        np.ndarray: Grayscale image
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return gray


def normalize_image(image, target_size=(600, 600)):
    """
    Normalize image: resize and enhance contrast
    
    Args:
        image (np.ndarray): Input image
        target_size (tuple): Target size (height, width)
    
    Returns:
        np.ndarray: Normalized image
    """
    # Resize image
    resized = cv2.resize(image, target_size)
    
    # Enhance contrast using CLAHE (Contrast Limited Adaptive Histogram Equalization)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced = clahe.apply(resized)
    
    return enhanced


def apply_bilateral_filter(image, diameter=9, sigma_color=75, sigma_space=75):
    """
    Apply bilateral filter to reduce noise while preserving edges
    
    Args:
        image (np.ndarray): Input image
        diameter (int): Diameter of each pixel neighborhood
        sigma_color (float): Filter sigma in the color space
        sigma_space (float): Filter sigma in the coordinate space
    
    Returns:
        np.ndarray: Filtered image
    """
    filtered = cv2.bilateralFilter(image, diameter, sigma_color, sigma_space)
    return filtered


def apply_edge_detection(image, threshold1=50, threshold2=150):
    """
    Apply Canny edge detection
    
    Args:
        image (np.ndarray): Input grayscale image
        threshold1 (float): Lower threshold
        threshold2 (float): Upper threshold
    
    Returns:
        np.ndarray: Edge-detected image (binary)
    """
    edges = cv2.Canny(image, threshold1, threshold2)
    return edges


def preprocess_kolam_image(image_path, target_size=(600, 600)):
    """
    Complete preprocessing pipeline for Kolam image
    
    Args:
        image_path (str): Path to image file
        target_size (tuple): Target size
    
    Returns:
        tuple: (original_image, grayscale, normalized, edge_detected)
    """
    # Load image
    original = load_image(image_path)
    
    # Convert to grayscale
    grayscale = convert_to_grayscale(original)
    
    # Normalize
    normalized = normalize_image(grayscale, target_size)
    
    # Apply bilateral filter for noise reduction
    filtered = apply_bilateral_filter(normalized)
    
    # Edge detection
    edges = apply_edge_detection(filtered)
    
    return original, grayscale, normalized, edges
