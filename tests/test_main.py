from src.main import detect_lane_lines, detect_vehicle_icons, detect_proximity_warnings, validate_bboxes, demo

def test_detect_lane_lines():
    bboxes = [
        {'class': 'lane_line', 'x': 10, 'y': 20, 'width': 30, 'height': 40},
        {'class': 'vehicle_icon', 'x': 50, 'y': 60, 'width': 70, 'height': 80}
    ]
    assert detect_lane_lines(bboxes) == [{'class': 'lane_line', 'x': 10, 'y': 20, 'width': 30, 'height': 40}]

def test_detect_vehicle_icons():
    bboxes = [
        {'class': 'lane_line', 'x': 10, 'y': 20, 'width': 30, 'height': 40},
        {'class': 'vehicle_icon', 'x': 50, 'y': 60, 'width': 70, 'height': 80}
    ]
    assert detect_vehicle_icons(bboxes) == [{'class': 'vehicle_icon', 'x': 50, 'y': 60, 'width': 70, 'height': 80}]

def test_detect_proximity_warnings():
    bboxes = [
        {'class': 'lane_line', 'x': 10, 'y': 20, 'width': 30, 'height': 40},
        {'class': 'proximity_warning', 'x': 50, 'y': 60, 'width': 70, 'height': 80}
    ]
    assert detect_proximity_warnings(bboxes) == [{'class': 'proximity_warning', 'x': 50, 'y': 60, 'width': 70, 'height': 80}]

def test_validate_bboxes():
    bboxes = [
        {'class': 'lane_line', 'x': 10, 'y': 20, 'width': 30, 'height': 40},
        {'class': 'vehicle_icon', 'x': 50, 'y': 60, 'width': 70, 'height': 80}
    ]
    assert validate_bboxes(bboxes) == [{'class': 'lane_line', 'x': 10, 'y': 20, 'width': 30, 'height': 40}, {'class': 'vehicle_icon', 'x': 50, 'y': 60, 'width': 70, 'height': 80}]

def test_demo():
    result = demo()
    assert result['lane_lines'] == [{'class': 'lane_line', 'height': 40, 'width': 30, 'x': 10, 'y': 20}]
    assert result['proximity_warnings'] == [{'class': 'proximity_warning', 'height': 120, 'width': 110, 'x': 90, 'y': 100}]
    assert result['validated_bboxes'] == [{'class': 'lane_line', 'height': 40, 'width': 30, 'x': 10, 'y': 20}, {'class': 'vehicle_icon', 'height': 80, 'width': 70, 'x': 50, 'y': 60}, {'class': 'proximity_warning', 'height': 120, 'width': 110, 'x': 90, 'y': 100}, {'class': 'other', 'height': 160, 'width': 150, 'x': 130, 'y': 140}]
    assert result['vehicle_icons'] == [{'class': 'vehicle_icon', 'height': 80, 'width': 70, 'x': 50, 'y': 60}]
