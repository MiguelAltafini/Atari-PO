import random
from constants import SHAPE_COLORS

# Representation of shapes and their rotations
# Each shape is a list of its rotations, where each rotation is a list of strings
# '0' represents a block, '.' represents empty space

S_SHAPE_TEMPLATE = [[
    '.....',
    '.....',
    '..00.',
    '.00..',
    '.....'
], [
    '.....',
    '..0..',
    '..00.',
    '...0.',
    '.....'
]]

Z_SHAPE_TEMPLATE = [[
    '.....',
    '.....',
    '.00..',
    '..00.',
    '.....'
], [
    '.....',
    '...0.',
    '..00.',
    '..0..',
    '.....'
]]

I_SHAPE_TEMPLATE = [[
    '..0..',
    '..0..',
    '..0..',
    '..0..',
    '.....'
], [
    '.....',
    '0000.',
    '.....',
    '.....',
    '.....'
]]

O_SHAPE_TEMPLATE = [[
    '.....',
    '.....',
    '.00..',
    '.00..',
    '.....'
]]

J_SHAPE_TEMPLATE = [[
    '.....',
    '.0...',
    '.000.',
    '.....',
    '.....'
], [
    '.....',
    '..00.',
    '..0..',
    '..0..',
    '.....'
], [
    '.....',
    '.....',
    '.000.',
    '...0.',
    '.....'
], [
    '.....',
    '..0..',
    '..0..',
    '.00..',
    '.....'
]]

L_SHAPE_TEMPLATE = [[
    '.....',
    '...0.',
    '.000.',
    '.....',
    '.....'
], [
    '.....',
    '..0..',
    '..0..',
    '..00.',
    '.....'
], [
    '.....',
    '.....',
    '.000.',
    '.0...',
    '.....'
], [
    '.....',
    '.00..',
    '..0..',
    '..0..',
    '.....'
]]

T_SHAPE_TEMPLATE = [[
    '.....',
    '..0..',
    '.000.',
    '.....',
    '.....'
], [
    '.....',
    '..0..',
    '..00.',
    '..0..',
    '.....'
], [
    '.....',
    '.....',
    '.000.',
    '..0..',
    '.....'
], [
    '.....',
    '..0..',
    '.00..',
    '..0..',
    '.....'
]]

SHAPES = [I_SHAPE_TEMPLATE, J_SHAPE_TEMPLATE, L_SHAPE_TEMPLATE, O_SHAPE_TEMPLATE, S_SHAPE_TEMPLATE, T_SHAPE_TEMPLATE, Z_SHAPE_TEMPLATE]

class Tetromino:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.type_idx = random.randint(0, len(SHAPES) - 1)
        self.shape = SHAPES[self.type_idx]
        self.color = SHAPE_COLORS[self.type_idx]
        self.rotation = 0

    def get_formatted_shape(self):
        """Returns the specific arrangement of the current rotation state for rendering."""
        return self.shape[self.rotation % len(self.shape)]

    def rotate(self, clockwise=True):
        if clockwise:
            self.rotation = (self.rotation + 1) % len(self.shape)
        else:
            self.rotation = (self.rotation - 1) % len(self.shape)
