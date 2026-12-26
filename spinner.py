"""iOS-style activity spinner, drawn as an MPV ASS overlay."""
import math

OVERLAY_ID = 62
CANVAS = (400, 870)
SPOKES = 8
STEP_SECONDS = .125  # Eight steps: one turn a second.
INNER_RADIUS, OUTER_RADIUS, SPOKE_WIDTH = 8.5, 19, 4.8
# Opacity of the bright spoke, then of each spoke behind it.
OPACITIES = (1, .82, .66, .52, .4, .31, .25, .21)
_CURVE = .55228475  # Bezier control length for a quarter circle.


def _spoke_path(index):
    """One capsule pointing outward; index 0 is at twelve o'clock."""
    angle = 2 * math.pi * index / SPOKES
    ux, uy = math.sin(angle), -math.cos(angle)
    r = SPOKE_WIDTH / 2
    k = r * _CURVE
    near, far = INNER_RADIUS + r, OUTER_RADIUS - r

    def point(along, side):
        x = CANVAS[0] / 2 + ux * along - uy * side
        y = CANVAS[1] / 2 + uy * along + ux * side
        return f'{x:.2f} {y:.2f}'

    def curve(*points):
        return 'b ' + ' '.join(point(*p) for p in points)

    return ' '.join((
        'm ' + point(near, r), 'l ' + point(far, r),
        curve((far + k, r), (far + r, k), (far + r, 0)),
        curve((far + r, -k), (far + k, -r), (far, -r)),
        'l ' + point(near, -r),
        curve((near - k, -r), (near - r, -k), (near - r, 0)),
        curve((near - r, k), (near - k, r), (near, r)),
    ))


_PATHS = tuple(_spoke_path(index) for index in range(SPOKES))


def spinner_command(step):
    """Return the MPV command that draws one animation step on black."""
    w, h = CANVAS
    lines = [rf'{{\an7\pos(0,0)\bord0\shad0\1c&H000000&\p1}}m 0 0 l {w} 0 {w} {h} 0 {h}']
    for index, path in enumerate(_PATHS):
        alpha = round(255 * (1 - OPACITIES[(step - index) % SPOKES]))
        lines.append(rf'{{\an7\pos(0,0)\bord0\shad0\1c&HFFFFFF&\1a&H{alpha:02X}&\p1}}{path}')
    return ['osd-overlay', OVERLAY_ID, 'ass-events', '\n'.join(lines), w, h]
