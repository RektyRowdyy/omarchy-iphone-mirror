"""Bottom-edge swipe: Home, or the app switcher when held.

iOS ignores plain touchscreen reports for system gestures. An Indigo digitizer
event can say that a touch started at an edge, so the swipe is sent that way.
"""
from pymobiledevice3.remote.xpc_message import XpcUInt64Type

FULL_SCALE = 65535
BOTTOM_ZONE = .04      # A press this close to the bottom can become a swipe.
START_DISTANCE = .015  # Upward movement that separates a swipe from a click.
EDGE_START_Y = .995
EVENT_START, EVENT_MOVE, EVENT_END = 0, 1, 2
EDGE_BOTTOM = 3
MAIN_SCREEN = 0


def bottom_swipe_event(x, y, event_type):
    return {
        'messageType': 'IndigoDigitizerEvent',
        'payload': {
            'pointOne': {'x': float(x), 'y': float(y)},
            'eventType': XpcUInt64Type(event_type),
            'edge': XpcUInt64Type(EDGE_BOTTOM),
            'target': XpcUInt64Type(MAIN_SCREEN),
        },
        'featureIdentifier': 'com.apple.coredevice.feature.remote.hid.digitizer',
    }


class BottomSwipe:
    """One press in the bottom zone. Positions are 0..65535 as displayed."""

    def __init__(self, position):
        self.x, self.y = (value / FULL_SCALE for value in position)
        self.origin_y = self.y
        self.service = None  # Set while iOS has the touch.

    @classmethod
    def at(cls, position):
        if position is None or position[1] < FULL_SCALE * (1 - BOTTOM_ZONE):
            return None
        return cls(position)

    @property
    def active(self):
        return self.service is not None

    def track(self, position):
        """Remember the position; return whether this is now a swipe up."""
        self.x, self.y = (value / FULL_SCALE for value in position)
        return self.active or self.origin_y - self.y >= START_DISTANCE

    async def begin(self, service):
        self.service = service
        await self._send(EVENT_START, EDGE_START_Y)
        await self.move()

    async def move(self):
        await self._send(EVENT_MOVE, self.y)

    async def end(self):
        if self.active:
            await self._send(EVENT_END, self.y)
            self.service = None

    async def _send(self, event_type, y):
        await self.service.service.send_request(bottom_swipe_event(self.x, y, event_type))
