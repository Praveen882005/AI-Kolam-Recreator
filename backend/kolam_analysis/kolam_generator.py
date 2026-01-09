"""
Kolam Generation Module
Algorithmically generates Kolam designs based on extracted design principles
Uses rule-based algorithms inspired by traditional Kolam drawing rules
"""

import numpy as np
import cv2
from PIL import Image, ImageDraw


class KolamGenerator:
    """
    Generates Kolam designs based on grid size and design parameters
    """
    
    def __init__(self, grid_size, dot_spacing=30):
        """
        Initialize Kolam generator
        
        Args:
            grid_size (tuple): (rows, cols) of dot grid
            dot_spacing (int): Pixel spacing between dots
        """
        self.grid_size = grid_size
        self.dot_spacing = dot_spacing
        self.canvas_size = (
            grid_size[1] * dot_spacing + 100,
            grid_size[0] * dot_spacing + 100
        )
        self.offset = 50
    
    def get_dot_position(self, row, col):
        """
        Calculate pixel position for a dot on the grid
        
        Args:
            row (int): Row index
            col (int): Column index
        
        Returns:
            tuple: (x, y) pixel coordinates
        """
        x = col * self.dot_spacing + self.offset
        y = row * self.dot_spacing + self.offset
        return (x, y)
    
    def generate_basic_kolam(self, dot_matrix=None):
        """
        Generate basic Kolam by connecting dots with curves
        
        Args:
            dot_matrix (np.ndarray): Binary matrix of dots (None = full grid)
        
        Returns:
            Image: PIL Image of generated Kolam
        """
        if dot_matrix is None:
            dot_matrix = np.ones(self.grid_size, dtype=int)
        
        # Create image
        img = Image.new('RGB', self.canvas_size, color='white')
        draw = ImageDraw.Draw(img)
        
        # Draw dots
        dot_radius = 4
        for row in range(dot_matrix.shape[0]):
            for col in range(dot_matrix.shape[1]):
                if dot_matrix[row, col] == 1:
                    x, y = self.get_dot_position(row, col)
                    draw.ellipse(
                        [x - dot_radius, y - dot_radius, x + dot_radius, y + dot_radius],
                        fill='black'
                    )
        
        # Draw connecting curves (simple rule: connect adjacent dots)
        line_width = 2
        for row in range(dot_matrix.shape[0]):
            for col in range(dot_matrix.shape[1] - 1):
                if dot_matrix[row, col] == 1 and dot_matrix[row, col + 1] == 1:
                    x1, y1 = self.get_dot_position(row, col)
                    x2, y2 = self.get_dot_position(row, col + 1)
                    draw.line([x1, y1, x2, y2], fill='black', width=line_width)
        
        return img
    
    def generate_curved_kolam(self, dot_matrix=None, curve_amplitude=5):
        """
        Generate Kolam with curved connections between dots
        
        Args:
            dot_matrix (np.ndarray): Binary matrix of dots
            curve_amplitude (int): Curve deviation from straight line
        
        Returns:
            Image: PIL Image of generated Kolam
        """
        if dot_matrix is None:
            dot_matrix = np.ones(self.grid_size, dtype=int)
        
        img = Image.new('RGB', self.canvas_size, color='white')
        draw = ImageDraw.Draw(img)
        
        # Draw dots
        dot_radius = 4
        for row in range(dot_matrix.shape[0]):
            for col in range(dot_matrix.shape[1]):
                if dot_matrix[row, col] == 1:
                    x, y = self.get_dot_position(row, col)
                    draw.ellipse(
                        [x - dot_radius, y - dot_radius, x + dot_radius, y + dot_radius],
                        fill='black'
                    )
        
        # Draw curved connections
        for row in range(dot_matrix.shape[0]):
            for col in range(dot_matrix.shape[1] - 1):
                if dot_matrix[row, col] == 1 and dot_matrix[row, col + 1] == 1:
                    x1, y1 = self.get_dot_position(row, col)
                    x2, y2 = self.get_dot_position(row, col + 1)
                    
                    # Create curved path using quadratic Bezier approximation
                    points = self._bezier_curve(x1, y1, x2, y2, curve_amplitude)
                    draw.line(points, fill='black', width=2)
        
        return img
    
    def generate_symmetric_kolam(self, dot_matrix=None, symmetry_type='vertical'):
        """
        Generate Kolam with specified symmetry
        
        Args:
            dot_matrix (np.ndarray): Base dot matrix
            symmetry_type (str): 'vertical', 'horizontal', or 'radial'
        
        Returns:
            Image: PIL Image of symmetric Kolam
        """
        if dot_matrix is None:
            dot_matrix = np.ones(self.grid_size, dtype=int)
        
        # Create symmetric dot matrix
        if symmetry_type == 'vertical':
            symmetric_matrix = self._apply_vertical_symmetry(dot_matrix)
        elif symmetry_type == 'horizontal':
            symmetric_matrix = self._apply_horizontal_symmetry(dot_matrix)
        elif symmetry_type == 'radial':
            symmetric_matrix = self._apply_radial_symmetry(dot_matrix)
        else:
            symmetric_matrix = dot_matrix
        
        return self.generate_curved_kolam(symmetric_matrix)
    
    def _bezier_curve(self, x1, y1, x2, y2, amplitude=5, steps=10):
        """
        Generate Bezier curve points between two points
        
        Args:
            x1, y1: Starting point
            x2, y2: Ending point
            amplitude: Curve deviation
            steps: Number of interpolation steps
        
        Returns:
            list: List of (x, y) points along the curve
        """
        points = []
        
        # Control point (midpoint with perpendicular offset)
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2
        
        # Perpendicular offset for curve
        dx = x2 - x1
        dy = y2 - y1
        offset_x = -dy / (np.sqrt(dx**2 + dy**2) + 1e-5) * amplitude
        offset_y = dx / (np.sqrt(dx**2 + dy**2) + 1e-5) * amplitude
        
        ctrl_x = mid_x + offset_x
        ctrl_y = mid_y + offset_y
        
        # Generate Bezier curve points
        for t in np.linspace(0, 1, steps):
            # Quadratic Bezier: B(t) = (1-t)²P0 + 2(1-t)tP1 + t²P2
            x = (1 - t)**2 * x1 + 2 * (1 - t) * t * ctrl_x + t**2 * x2
            y = (1 - t)**2 * y1 + 2 * (1 - t) * t * ctrl_y + t**2 * y2
            points.append((int(x), int(y)))
        
        return points
    
    def _apply_vertical_symmetry(self, dot_matrix):
        """Apply vertical axis symmetry to dot matrix"""
        symmetric = dot_matrix.copy()
        mid_col = dot_matrix.shape[1] // 2
        
        for row in range(dot_matrix.shape[0]):
            for col in range(mid_col):
                if dot_matrix[row, col] == 1:
                    symmetric[row, dot_matrix.shape[1] - 1 - col] = 1
        
        return symmetric
    
    def _apply_horizontal_symmetry(self, dot_matrix):
        """Apply horizontal axis symmetry to dot matrix"""
        symmetric = dot_matrix.copy()
        mid_row = dot_matrix.shape[0] // 2
        
        for row in range(mid_row):
            for col in range(dot_matrix.shape[1]):
                if dot_matrix[row, col] == 1:
                    symmetric[dot_matrix.shape[0] - 1 - row, col] = 1
        
        return symmetric
    
    def _apply_radial_symmetry(self, dot_matrix):
        """Apply radial (rotational) symmetry to dot matrix"""
        symmetric = dot_matrix.copy()
        center_row = dot_matrix.shape[0] // 2
        center_col = dot_matrix.shape[1] // 2
        
        for row in range(dot_matrix.shape[0]):
            for col in range(dot_matrix.shape[1]):
                if dot_matrix[row, col] == 1:
                    # Rotate 180 degrees around center
                    new_row = dot_matrix.shape[0] - 1 - row
                    new_col = dot_matrix.shape[1] - 1 - col
                    if 0 <= new_row < dot_matrix.shape[0] and 0 <= new_col < dot_matrix.shape[1]:
                        symmetric[new_row, new_col] = 1
        
        return symmetric
    
    def to_svg(self, dot_matrix=None, symmetry_type='vertical'):
        """
        Generate SVG representation of Kolam
        
        Args:
            dot_matrix (np.ndarray): Dot matrix
            symmetry_type (str): Type of symmetry
        
        Returns:
            str: SVG string
        """
        if dot_matrix is None:
            dot_matrix = np.ones(self.grid_size, dtype=int)
        
        # Apply symmetry
        if symmetry_type == 'vertical':
            dot_matrix = self._apply_vertical_symmetry(dot_matrix)
        elif symmetry_type == 'horizontal':
            dot_matrix = self._apply_horizontal_symmetry(dot_matrix)
        elif symmetry_type == 'radial':
            dot_matrix = self._apply_radial_symmetry(dot_matrix)
        
        svg_lines = [
            f'<svg width="{self.canvas_size[0]}" height="{self.canvas_size[1]}" xmlns="http://www.w3.org/2000/svg">',
            '<rect width="100%" height="100%" fill="white"/>',
        ]
        
        dot_radius = 4
        
        # Draw lines connecting dots
        for row in range(dot_matrix.shape[0]):
            for col in range(dot_matrix.shape[1] - 1):
                if dot_matrix[row, col] == 1 and dot_matrix[row, col + 1] == 1:
                    x1, y1 = self.get_dot_position(row, col)
                    x2, y2 = self.get_dot_position(row, col + 1)
                    svg_lines.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="black" stroke-width="2"/>')
        
        # Draw dots
        for row in range(dot_matrix.shape[0]):
            for col in range(dot_matrix.shape[1]):
                if dot_matrix[row, col] == 1:
                    x, y = self.get_dot_position(row, col)
                    svg_lines.append(f'<circle cx="{x}" cy="{y}" r="{dot_radius}" fill="black"/>')
        
        svg_lines.append('</svg>')
        
        return '\n'.join(svg_lines)
