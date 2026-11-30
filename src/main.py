import json

def detect_lane_lines(bboxes: list) -> list:
    """Detect lane lines."""
    return [bbox for bbox in bboxes if bbox['class'] == 'lane_line']

def detect_vehicle_icons(bboxes: list) -> list:
    """Detect vehicle icons."""
    return [bbox for bbox in bboxes if bbox['class'] == 'vehicle_icon']

def detect_proximity_warnings(bboxes: list) -> list:
    """Detect proximity warnings."""
    return [bbox for bbox in bboxes if bbox['class'] == 'proximity_warning']

def validate_bboxes(bboxes: list) -> list:
    """Validate bounding boxes."""
    return [bbox for bbox in bboxes if 'x' in bbox and 'y' in bbox and 'width' in bbox and 'height' in bbox]

def demo() -> dict:
    """Run the demo."""
    bboxes = [
        {'class': 'lane_line', 'x': 10, 'y': 20, 'width': 30, 'height': 40},
        {'class': 'vehicle_icon', 'x': 50, 'y': 60, 'width': 70, 'height': 80},
        {'class': 'proximity_warning', 'x': 90, 'y': 100, 'width': 110, 'height': 120},
        {'class': 'other', 'x': 130, 'y': 140, 'width': 150, 'height': 160}
    ]
    return {
        'lane_lines': detect_lane_lines(bboxes),
        'vehicle_icons': detect_vehicle_icons(bboxes),
        'proximity_warnings': detect_proximity_warnings(bboxes),
        'validated_bboxes': validate_bboxes(bboxes)
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
