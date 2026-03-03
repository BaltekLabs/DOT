import pygame
import math
import random
import colorsys

# Initialize Pygame
pygame.init()

# Set up the display
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Zen Circle")

# Colors - changed background to black
black = (0, 0, 0)
white = (255, 255, 255)
background_color = black

# Circle parameters
center_x = width // 2
center_y = height // 2
radius = 150
num_points = 300
points = []
line_thickness = 2

# Enhanced noise parameters with faster base speed
noise_offsets = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(num_points)]
base_speed = 0.08
amplitude_base = 15

def get_dynamic_amplitude(t):
    return amplitude_base * (1 + 0.5 * math.sin(t * 0.6))

def get_dynamic_speed(t):
    return base_speed * (1 + 0.3 * math.sin(t * 0.45))

def get_color(t):
    # Adjusted for better visibility on black background
    # Higher value (brightness) for better contrast
    hue = (math.sin(t * 0.1) + 1) / 2
    rgb = colorsys.hsv_to_rgb(hue, 0.8, 1.0)  # Increased brightness
    return tuple(int(x * 255) for x in rgb)

def smooth_noise(t, offset_x, offset_y, i):
    pos_factor = i / num_points
    
    # Increased frequencies further
    primary = math.sin(t * 2.0 + offset_x + pos_factor) * 0.5
    secondary = math.sin(t * 1.5 + offset_y - pos_factor * 2) * 0.3
    tertiary = math.sin(t * 0.9 + offset_x + offset_y + pos_factor * 4) * 0.2
    
    group_wave = math.sin(pos_factor * 6 + t * 1.2) * 0.3
    
    return primary + secondary + tertiary + group_wave

def interpolate_points(points, factor=0.3):
    smoothed = []
    num = len(points)
    for i in range(num):
        prev_2 = points[(i - 2) % num]
        prev_1 = points[(i - 1) % num]
        curr = points[i]
        next_1 = points[(i + 1) % num]
        next_2 = points[(i + 2) % num]
        
        x = curr[0] * (1 - factor) + factor * (
            prev_2[0] * 0.1 + 
            prev_1[0] * 0.2 + 
            next_1[0] * 0.2 + 
            next_2[0] * 0.1)
        
        y = curr[1] * (1 - factor) + factor * (
            prev_2[1] * 0.1 + 
            prev_1[1] * 0.2 + 
            next_1[1] * 0.2 + 
            next_2[1] * 0.1)
        
        smoothed.append((x, y))
    return smoothed

def morph_points(t):
    new_points = []
    current_amplitude = get_dynamic_amplitude(t)
    
    for i in range(num_points):
        angle = i * 2 * math.pi / num_points
        offset_x, offset_y = noise_offsets[i]
        
        noise_value = smooth_noise(t, offset_x, offset_y, i) * current_amplitude
        
        pos_factor = i / num_points
        wave = math.sin(t * 1.8 + pos_factor * 4) * 3
        
        current_radius = radius + noise_value + wave
        
        ellipse_factor = 1 + 0.1 * math.sin(t * 1.2)
        x = center_x + current_radius * math.cos(angle) * ellipse_factor
        y = center_y + current_radius * math.sin(angle)
        new_points.append((x, y))
    
    smoothed_points = new_points
    smooth_factors = [0.3, 0.2]
    for factor in smooth_factors:
        smoothed_points = interpolate_points(smoothed_points, factor)
    
    return smoothed_points

# Main loop
running = True
clock = pygame.time.Clock()
time = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Changed background fill to black
    screen.fill(background_color)
    
    time += get_dynamic_speed(time)
    
    current_points = morph_points(time)
    
    # Draw filled circle with changing color
    pygame.draw.polygon(screen, get_color(time), current_points)
    # Draw white outline (changed from black for visibility)
    pygame.draw.lines(screen, white, True, current_points, line_thickness)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()