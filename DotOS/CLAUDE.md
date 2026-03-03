# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Dot is a Python-based creative visualization project using Pygame. The main component is "Zen Circle," an animated visual effect with dynamic colors and smooth noise patterns. The project includes development progress documentation and a Python virtual environment.

## Repository Structure

```
Dot/
├── base.py           # Main Zen Circle visualization script
├── dot/              # Python virtual environment
├── progress.md       # Development progress log
├── progress2.md      # Additional progress notes
├── progress3.md      # Further progress documentation
└── progress4.md      # Latest progress updates
```

## Development Commands

### Environment Setup

```bash
# Activate virtual environment
# Windows:
dot\Scripts\activate

# Unix/MacOS:
source dot/bin/activate

# Install dependencies (if requirements.txt exists)
pip install pygame
```

### Running the Visualization

```bash
# Activate environment first
dot\Scripts\activate

# Run the Zen Circle visualization
python base.py

# The window will open showing the animated circle
# Close window or press ESC to exit
```

## Code Architecture

### Main Script (base.py)

**Zen Circle Visualization:**
- Pygame-based real-time animation
- 800x600 window with black background
- Animated circle with 300 points
- Dynamic color cycling using HSV color space
- Smooth noise-based deformations
- Real-time rendering at target framerate

**Key Parameters:**
- Window: 800x600 pixels
- Circle radius: 150 pixels
- Points: 300 (high resolution)
- Base animation speed: 0.08
- Amplitude: 15 (dynamically adjusted)
- Color: HSV-based cycling for smooth transitions

**Animation Features:**
1. **Dynamic Amplitude** - Varies with sine wave over time
2. **Dynamic Speed** - Animation speed modulates smoothly
3. **Smooth Noise** - Multi-frequency noise for organic movement
4. **Color Cycling** - Continuous hue rotation in HSV space
5. **High Contrast** - Optimized for black background visibility

### Virtual Environment (dot/)

Python virtual environment containing:
- Pygame library
- Required dependencies
- Isolated Python installation

## Development Notes

### Pygame Basics

The visualization uses core Pygame features:
- `pygame.init()` - Initialize Pygame subsystems
- `pygame.display` - Window and rendering
- `pygame.draw.line()` - Draw connecting lines between points
- Event loop for window management
- Clock for framerate control

### Mathematical Components

**Noise Generation:**
- Multiple sine waves combined
- Position-dependent offsets
- Time-based animation
- Smooth organic movement

**Color System:**
- HSV to RGB conversion via colorsys
- Hue cycles through full spectrum
- High saturation (0.8) and value (1.0) for visibility
- Smooth transitions

**Circle Deformation:**
- Polar coordinates (angle, radius)
- Noise added to radius
- Points connected in sequence
- Smooth wraparound

### Performance

- Target: 60 FPS
- 300 points recalculated per frame
- Line drawing for connections
- Minimal computational overhead

## Common Workflows

### Modifying the Visualization

**Adjust Circle Size:**
```python
radius = 200  # Change from 150
```

**Change Animation Speed:**
```python
base_speed = 0.1  # Increase from 0.08
```

**Alter Color Scheme:**
```python
# Modify in get_color() function
rgb = colorsys.hsv_to_rgb(hue, saturation, brightness)
```

**Add More Points:**
```python
num_points = 500  # Increase from 300
```

### Adding New Features

1. Edit `base.py`
2. Test changes by running script
3. Document in progress.md
4. Commit updates

### Creating New Visualizations

1. Copy `base.py` as template
2. Modify animation logic
3. Adjust parameters
4. Document in new progress file

## Progress Documentation

The `progress*.md` files contain development notes:
- Feature implementations
- Parameter tuning
- Visual experimentation
- Performance optimizations
- Ideas for future enhancements

Check these files for project history and planned features.

## Dependencies

**Required:**
- Python 3.7+
- Pygame (latest version)

**Installation:**
```bash
pip install pygame
```

## Running Without Virtual Environment

If the virtual environment has issues:
```bash
# Install pygame globally
pip install pygame

# Run directly
python base.py
```
