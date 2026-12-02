\# CS407 Final Project - Crazy Taxi Object Detection



\## The Project Description



This project uses Raspberry Pi 4, a USB webcam, ROS2, and YOLO to detect objects from the Crazy Taxi game. YOLO model was trained to recognize three different classes:



\- Human

\- Bus

\- Semi



\## YOLO Training



the images were taken from Crazy Taxi gameplay and labeled for the three object classes. dataset was then split into training and validation images



model was trained using YOLO11n for 50 epochs. The trained model is saved as `best.pt`.



\## Raspberry Pi



The trained YOLO model was transferred to a Raspberry Pi 4 running Ubuntu. Ultralytics YOLO, PyTorch, OpenCV, and ROS2 Humble are used on the Raspberry Pi.



The model was tested on the Raspberry Pi and successfully detected objects in a test image.



\## ROS2



Two Python programs are used for the ROS2 portion of the project:



\- `camera\_publisher.py` - Captures images from the USB webcam and publishes them to the `camera/image` ROS2 topic.

\- `yolo\_subscriber.py` - Subscribes to the camera images and runs the trained YOLO model on each image.



The ROS2 test successfully sent live webcam images to the YOLO subscriber and detected a human from a Crazy Taxi image displayed in front of the webcam.



\## Hardware



\- Raspberry Pi 4

\- Logitech C270 USB Webcam

\- GoPiGo Robot

\- Computer used for YOLO training



\## Files



\- `best.pt` - Trained YOLO model

\- `camera\_publisher.py` - ROS2 camera publisher

\- `yolo\_subscriber.py` - ROS2 YOLO subscriber

\- `data.yaml` - YOLO dataset configuration

\- `dataset/` - Training and validation dataset

\- `split\_data.py` - Dataset splitting script

\- `test\_prediction.jpg` - Example YOLO prediction result

