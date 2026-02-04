from PIL import Image, ImageDraw

# Scale: 1 meter = 100 pixels
SCALE = 100

# Floor dimensions in meters (from matrix: 20 columns x 12 rows)
FLOOR_LENGTH_M = 20
FLOOR_BREADTH_M = 12

# Canvas size in pixels
CANVAS_WIDTH = FLOOR_LENGTH_M * SCALE   # 2000 pixels
CANVAS_HEIGHT = FLOOR_BREADTH_M * SCALE  # 1200 pixels

# Colors
GREY = (128, 128, 128)  # Main floor (0s in matrix)
SAND = (194, 178, 128)  # Special marked region (1s in matrix)

# Matrix representation of the floor (12 rows x 20 columns)
# 0 = grey, 1 = sand/special region
floor_matrix = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

# Create image with grey background
image = Image.new('RGB', (CANVAS_WIDTH, CANVAS_HEIGHT), GREY)
draw = ImageDraw.Draw(image)

# Draw the special regions based on matrix
for row_idx, row in enumerate(floor_matrix):
    for col_idx, cell in enumerate(row):
        if cell == 1:
            # Calculate pixel coordinates
            # Each cell is SCALE x SCALE pixels
            left = col_idx * SCALE
            top = row_idx * SCALE
            right = left + SCALE
            bottom = top + SCALE
            draw.rectangle([left, top, right, bottom], fill=SAND)

# Save the image
output_path = 'materials/textures/floor_texture.png'
image.save(output_path)
print(f"Texture image saved as '{output_path}'")
print(f"Canvas size: {CANVAS_WIDTH}x{CANVAS_HEIGHT} pixels")
print(f"Floor dimensions: {FLOOR_LENGTH_M}m x {FLOOR_BREADTH_M}m")
print(f"Special region: 2m x 2m at position (4m, 5m) from top-left")
