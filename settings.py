# my official screen resolution :- 1536x864
import pygame as pg
import math

pg.init()

# Get display info
info = pg.display.Info()
width = info.current_w
height = info.current_h
# width = 1200
# height = 800
res = width,height
half_width = width // 2
half_height = height // 2
FPS = 0

# player info
player_pos = 1.5, 5
player_angle = 0
player_speed = 0.004
player_rotation_speed = 0.002
player_size_scale = 60
player_max_health = 100

# mouse control
mouse_sensitivity = 0.00015
mouse_max_rel = 40
mouse_border_left = 100
mouse_border_right = width - mouse_border_left

# floor color
floor_color = (30, 30, 30)

# ray casting settings
fov = math.pi / 3
half_fov = fov / 2
num_rays = width // 2
half_num_rays = num_rays // 2
delta_angle = fov / num_rays
max_depth = 20

screen_distance = half_width / math.tan(half_fov)
scale = width // num_rays

# texture settings
texture_size = 256
half_texture_size = texture_size // 2
