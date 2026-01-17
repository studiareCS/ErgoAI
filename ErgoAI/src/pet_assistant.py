"""
Pet Assistant Module
Creates a floating, transparent pet assistant with speech bubble
"""

import tkinter as tk
from PIL import Image, ImageTk
import random
import time
import os
import math
import platform
from typing import Dict, List, Optional


class PetAssistant:
    """Floating transparent pet assistant that shows posture status"""

    def __init__(self, pet_images_dir: str, messages: Dict[str, List[str]],
                 colors: Dict[str, tuple], position: tuple = (50, 50)):
        """
        Initialize pet assistant

        Args:
            pet_images_dir: Directory containing pet images
            messages: Dictionary of messages for each status
            colors: Dictionary of colors for each status (RGB format)
            position: Initial (x, y) position on screen
        """
        self.pet_images_dir = pet_images_dir
        self.messages = messages
        self.colors = colors
        self.current_status = 'no_detection'
        self.current_message = ""
        self.last_message_time = time.time()
        self.message_interval = 5.0

        # Pet images for each status
        self.pet_images: Dict[str, Optional[ImageTk.PhotoImage]] = {
            'good': None,
            'intermediate': None,
            'bad': None,
            'no_detection': None
        }

        # Create window
        self.window = tk.Tk()
        self.window.title("ErgoAI Pet Assistant")

        # Remove window decorations (no title bar, borders)
        self.window.overrideredirect(True)

        # Make window stay on top
        self.window.attributes('-topmost', True)

        # Set window size
        self.window_width = 300
        self.window_height = 350
        self.window.geometry(f"{self.window_width}x{self.window_height}+{position[0]}+{position[1]}")

        # Background color - use a nice subtle color since true transparency
        # is not well supported across all Linux desktop environments
        self.bg_color = '#2D2D2D'  # Dark gray, less intrusive
        self.window.config(bg=self.bg_color)

        # Try to enable transparency on Windows
        if platform.system() == 'Windows':
            try:
                self.window.attributes('-transparentcolor', self.bg_color)
            except:
                pass

        # Set slight transparency on Linux/Windows
        try:
            self.window.attributes('-alpha', 0.95)
        except:
            pass

        # Create canvas
        self.canvas = tk.Canvas(
            self.window,
            width=self.window_width,
            height=self.window_height,
            bg=self.bg_color,
            highlightthickness=0
        )
        self.canvas.pack()

        # Make canvas draggable
        self.canvas.bind('<Button-1>', self.start_move)
        self.canvas.bind('<B1-Motion>', self.on_move)

        # Right-click to close
        self.canvas.bind('<Button-3>', lambda e: self.close())

        # Variables for dragging
        self.x_offset = 0
        self.y_offset = 0

        # Animation variables
        self.frame_count = 0
        self.animation_speed = 50  # milliseconds

        # Load pet images for each status
        self.load_pet_images()

        # Initialize message
        self.update_message()

        # Start animation loop
        self.animate()

    def load_pet_images(self):
        """Load pet images for each status from assets folder"""
        if not os.path.exists(self.pet_images_dir):
            print(f"Warning: Pet images directory not found: {self.pet_images_dir}")
            return

        # Map status to image filename
        image_map = {
            'good': 'green_dog.png',
            'intermediate': 'yellow_dog.png',
            'bad': 'red_dog.png',
            'no_detection': 'doctor_dog.png'  # Default/searching image
        }

        for status, filename in image_map.items():
            image_path = os.path.join(self.pet_images_dir, filename)

            if os.path.exists(image_path):
                try:
                    pil_image = Image.open(image_path)

                    # Convert to RGBA if not already
                    if pil_image.mode != 'RGBA':
                        pil_image = pil_image.convert('RGBA')

                    # Resize to fit (keep aspect ratio)
                    max_size = (180, 180)
                    pil_image.thumbnail(max_size, Image.Resampling.LANCZOS)

                    self.pet_images[status] = ImageTk.PhotoImage(pil_image)
                    print(f"Loaded {status} image: {image_path}")

                except Exception as e:
                    print(f"Error loading {status} image: {e}")
            else:
                print(f"Warning: Image not found for {status}: {image_path}")

        # Fallback: if no_detection image not found, use any available
        if self.pet_images['no_detection'] is None:
            for status, img in self.pet_images.items():
                if img is not None:
                    self.pet_images['no_detection'] = img
                    break

    def start_move(self, event):
        """Start dragging the window"""
        self.x_offset = event.x
        self.y_offset = event.y

    def on_move(self, event):
        """Handle window dragging"""
        x = self.window.winfo_x() + event.x - self.x_offset
        y = self.window.winfo_y() + event.y - self.y_offset
        self.window.geometry(f"+{x}+{y}")

    def update_status(self, status: str):
        """
        Update the pet's status

        Args:
            status: 'good', 'intermediate', 'bad', or 'no_detection'
        """
        if status != self.current_status:
            self.current_status = status
            self.update_message()

    def update_message(self):
        """Update the message based on current status"""
        messages_list = self.messages.get(self.current_status, ["..."])
        self.current_message = random.choice(messages_list)
        self.last_message_time = time.time()

    def draw_pet(self):
        """Draw the pet and speech bubble on canvas"""
        self.canvas.delete('all')

        # Pet position (centered horizontally, in lower portion)
        pet_x = self.window_width // 2
        pet_y = self.window_height - 100

        # Animation bounce
        bounce = int(abs(math.sin(self.frame_count * 0.08)) * 8)

        # Get current pet image
        current_image = self.pet_images.get(self.current_status)

        # Fallback to any available image
        if current_image is None:
            for img in self.pet_images.values():
                if img is not None:
                    current_image = img
                    break

        if current_image:
            self.canvas.create_image(pet_x, pet_y - bounce, image=current_image)
        else:
            # Draw simple circle as fallback
            self.draw_fallback_pet(pet_x, pet_y - bounce)

        # Draw speech bubble above the pet
        self.draw_speech_bubble(pet_x, pet_y - 120 - bounce)

    def draw_fallback_pet(self, x: int, y: int):
        """Draw a simple fallback pet if no images available"""
        color_map = {
            'good': '#4CAF50',
            'intermediate': '#FFC107',
            'bad': '#F44336',
            'no_detection': '#9E9E9E'
        }
        color = color_map.get(self.current_status, '#9E9E9E')

        # Simple circle face
        self.canvas.create_oval(x - 40, y - 40, x + 40, y + 40,
                                fill=color, outline='#333', width=3)
        # Eyes
        self.canvas.create_oval(x - 15, y - 10, x - 5, y, fill='white')
        self.canvas.create_oval(x + 5, y - 10, x + 15, y, fill='white')
        self.canvas.create_oval(x - 12, y - 7, x - 8, y - 3, fill='black')
        self.canvas.create_oval(x + 8, y - 7, x + 12, y - 3, fill='black')

    def draw_speech_bubble(self, x: int, y: int):
        """Draw speech bubble with message"""
        # Check if we need to update the message
        if time.time() - self.last_message_time > self.message_interval:
            self.update_message()

        if not self.current_message:
            return

        # Bubble dimensions
        padding = 15
        bubble_width = self.window_width - 40
        bubble_height = 80

        # Bubble position (centered)
        bubble_x = (self.window_width - bubble_width) // 2
        bubble_y = y - bubble_height - 20

        # Bubble colors based on status
        bubble_colors = {
            'good': ('#E8F5E9', '#4CAF50'),      # Light green bg, green border
            'intermediate': ('#FFF9C4', '#FFC107'),  # Light yellow bg, yellow border
            'bad': ('#FFEBEE', '#F44336'),       # Light red bg, red border
            'no_detection': ('#F5F5F5', '#9E9E9E')  # Light gray bg, gray border
        }
        bg_color, border_color = bubble_colors.get(self.current_status, ('#FFFFFF', '#333333'))

        # Draw rounded rectangle bubble
        self.draw_rounded_rect(bubble_x, bubble_y, bubble_width, bubble_height,
                               radius=15, fill=bg_color, outline=border_color, width=2)

        # Draw pointer (triangle pointing down to pet)
        pointer_points = [
            x - 10, bubble_y + bubble_height,     # Left point
            x + 10, bubble_y + bubble_height,     # Right point
            x, bubble_y + bubble_height + 15      # Bottom point
        ]
        self.canvas.create_polygon(pointer_points, fill=bg_color, outline=border_color, width=2)

        # Cover the line between bubble and pointer
        self.canvas.create_line(x - 8, bubble_y + bubble_height,
                               x + 8, bubble_y + bubble_height,
                               fill=bg_color, width=4)

        # Message text
        text_colors = {
            'good': '#2E7D32',
            'intermediate': '#F57C00',
            'bad': '#C62828',
            'no_detection': '#757575'
        }
        text_color = text_colors.get(self.current_status, '#000000')

        self.canvas.create_text(
            bubble_x + bubble_width // 2,
            bubble_y + bubble_height // 2,
            text=self.current_message,
            font=('Arial', 11, 'bold'),
            fill=text_color,
            width=bubble_width - 20,
            justify='center'
        )

    def draw_rounded_rect(self, x: int, y: int, rect_width: int, rect_height: int,
                          radius: int = 10, **kwargs):
        """Draw a rounded rectangle"""
        points = [
            x + radius, y,
            x + rect_width - radius, y,
            x + rect_width, y,
            x + rect_width, y + radius,
            x + rect_width, y + rect_height - radius,
            x + rect_width, y + rect_height,
            x + rect_width - radius, y + rect_height,
            x + radius, y + rect_height,
            x, y + rect_height,
            x, y + rect_height - radius,
            x, y + radius,
            x, y
        ]
        return self.canvas.create_polygon(points, smooth=True, **kwargs)

    def animate(self):
        """Animation loop"""
        self.frame_count += 1
        self.draw_pet()

        # Schedule next frame
        self.window.after(self.animation_speed, self.animate)

    def close(self):
        """Close the assistant window"""
        try:
            self.window.quit()
            self.window.destroy()
        except:
            pass

    def update(self):
        """Update the tkinter window (call in main loop)"""
        try:
            self.window.update()
        except tk.TclError:
            # Window was closed
            pass
