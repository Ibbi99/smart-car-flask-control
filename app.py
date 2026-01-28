#!/usr/bin/env python
# coding: utf-8

import os
from flask import Flask, render_template
from car import YB_Pcb_Car

app = Flask(__name__, template_folder='.')

VIDEO_STREAM_URL = os.getenv(
    "VIDEO_STREAM_URL",
    "http://<ROBOT_IP>:<PORT>/video_feed"
)

# Servo position state
servo_positions = {
    'horizontal': 90,
    'vertical': 90
}
ANGLE_STEP = 20


@app.route('/robot')
def robot():
    return render_template(
        'index.html',
        video_stream_url=VIDEO_STREAM_URL
    )


@app.route('/forward', methods=['POST'])
def forward():
    car = YB_Pcb_Car()
    car.Car_Run(150, 150)
    return "forward"


@app.route('/backward', methods=['POST'])
def backward():
    car = YB_Pcb_Car()
    car.Car_Back(150, 150)
    return "backward"


@app.route('/left', methods=['POST'])
def left():
    car = YB_Pcb_Car()
    car.Car_Left(150, 150)
    return "left"


@app.route('/right', methods=['POST'])
def right():
    car = YB_Pcb_Car()
    car.Car_Right(150, 150)
    return "right"


@app.route('/stop', methods=['POST'])
def stop():
    car = YB_Pcb_Car()
    car.Car_Stop()
    return "stop"


@app.route('/servo_left', methods=['POST'])
def servo_left():
    car = YB_Pcb_Car()
    servo_positions['horizontal'] = min(180, servo_positions['horizontal'] + ANGLE_STEP)
    car.Ctrl_Servo(2, servo_positions['horizontal'])
    return "servo_left"


@app.route('/servo_right', methods=['POST'])
def servo_right():
    car = YB_Pcb_Car()
    servo_positions['horizontal'] = max(0, servo_positions['horizontal'] - ANGLE_STEP)
    car.Ctrl_Servo(2, servo_positions['horizontal'])
    return "servo_right"


@app.route('/servo_up', methods=['POST'])
def servo_up():
    car = YB_Pcb_Car()
    servo_positions['vertical'] = max(0, servo_positions['vertical'] - ANGLE_STEP)
    car.Ctrl_Servo(1, servo_positions['vertical'])
    return "servo_up"


@app.route('/servo_down', methods=['POST'])
def servo_down():
    car = YB_Pcb_Car()
    servo_positions['vertical'] = min(180, servo_positions['vertical'] + ANGLE_STEP)
    car.Ctrl_Servo(1, servo_positions['vertical'])
    return "servo_down"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
