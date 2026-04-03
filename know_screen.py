import pygame

pygame.init()

# Get display info
info = pygame.display.Info()
screen_width = info.current_w
screen_height = info.current_h

# Use fullscreen mode with the detected resolution
# screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)

print(f"Screen resolution: {screen_width}x{screen_height}")
