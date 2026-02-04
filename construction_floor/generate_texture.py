from PIL import Image, ImageDraw

# Scale: 1 meter = 100 pixels
SCALE = 100

# Wall dimensions in meters
WALL_WIDTH_M = 10
WALL_HEIGHT_M = 6

# Canvas size in pixels
CANVAS_WIDTH = WALL_WIDTH_M * SCALE  # 1000 pixels
CANVAS_HEIGHT = WALL_HEIGHT_M * SCALE  # 600 pixels

# Colors
GREY = (128, 128, 128)
SAND = (194, 178, 128)

# Rectangle dimensions in meters
RECT_WIDTH_M = 2
RECT_HEIGHT_M = 2

# Rectangle dimensions in pixels
RECT_WIDTH = RECT_WIDTH_M * SCALE  # 200 pixels
RECT_HEIGHT = RECT_HEIGHT_M * SCALE  # 200 pixels

# Rectangle position
RECT_LEFT = 2 * SCALE  # 200 pixels from left edge
RECT_TOP = (CANVAS_HEIGHT - RECT_HEIGHT) // 2  # Vertically centered

# Create image with grey background
image = Image.new('RGB', (CANVAS_WIDTH, CANVAS_HEIGHT), GREY)

# Draw sand-colored rectangle
draw = ImageDraw.Draw(image)
draw.rectangle(
    [RECT_LEFT, RECT_TOP, RECT_LEFT + RECT_WIDTH, RECT_TOP + RECT_HEIGHT],
    fill=SAND
)

# Save the image
image.save('wall_texture.png')
print(f"Texture image saved as 'wall_texture.png'")
print(f"Canvas size: {CANVAS_WIDTH}x{CANVAS_HEIGHT} pixels")
print(f"Rectangle: {RECT_WIDTH}x{RECT_HEIGHT} pixels at position ({RECT_LEFT}, {RECT_TOP})")
