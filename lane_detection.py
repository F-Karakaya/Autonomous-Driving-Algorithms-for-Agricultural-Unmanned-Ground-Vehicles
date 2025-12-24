#!/usr/bin/env python3
"""
Autonomous Lane Following and Obstacle Avoidance Node
-----------------------------------------------------

This ROS node performs autonomous navigation for an agricultural
unmanned ground vehicle (UGV) using:

- RGB camera for crop row (lane) detection
- LiDAR for obstacle awareness
- Differential drive control via /cmd_vel

The system combines vision-based path tracking with LiDAR-based
reactive obstacle avoidance.
"""

import cv2
import numpy as np
import rospy

from sensor_msgs.msg import Image, LaserScan
from geometry_msgs.msg import Twist
from cv_bridge import CvBridge


class LaneFollowerUGV:
    """
    LaneFollowerUGV implements crop row tracking using camera input
    and obstacle avoidance using LiDAR data.
    """

    def __init__(self):
        # Initialize ROS node
        rospy.init_node("lane_follower_ugv", anonymous=False)

        # ROS utilities
        self.bridge = CvBridge()
        self.cmd_pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)

        # Subscribers
        rospy.Subscriber("/camera/rgb/image_raw", Image, self.camera_callback)
        rospy.Subscriber("/scan", LaserScan, self.lidar_callback)

        # Velocity message
        self.cmd_msg = Twist()

        # LiDAR region distances (in meters)
        self.regions = {
            "front_left": 1.0,
            "front": 1.0,
            "front_right": 1.0
        }

        rospy.loginfo("Lane Follower UGV node started.")
        rospy.spin()

    # ------------------------------------------------------------------
    # LiDAR Callback
    # ------------------------------------------------------------------
    def lidar_callback(self, scan_msg: LaserScan):
        """
        Processes LiDAR scan data and divides it into angular regions
        to detect obstacles around the robot.
        """

        ranges = np.array(scan_msg.ranges)

        # Clip infinite and NaN values
        ranges = np.nan_to_num(ranges, nan=1.0, posinf=1.0, neginf=1.0)

        self.regions = {
            "front": min(np.min(ranges[0:10]), np.min(ranges[-10:])),
            "front_left": min(np.min(ranges[10:50]), 1.0),
            "front_right": min(np.min(ranges[-50:-10]), 1.0),
        }

    # ------------------------------------------------------------------
    # Camera Callback
    # ------------------------------------------------------------------
    def camera_callback(self, image_msg: Image):
        """
        Processes camera images to detect crop rows (green/yellow tones)
        and computes steering commands accordingly.
        """

        # Convert ROS image to OpenCV format
        frame = self.bridge.imgmsg_to_cv2(image_msg, desired_encoding="bgr8")
        height, width, _ = frame.shape

        # Convert BGR to HSV for color segmentation
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        # Define crop row color range (green/yellow plants)
        lower_color = np.array([30, 25, 25])
        upper_color = np.array([78, 255, 255])

        mask = cv2.inRange(hsv, lower_color, upper_color)
        masked_result = cv2.bitwise_and(frame, frame, mask=mask)

        # Calculate centroid of detected crop row
        moments = cv2.moments(mask)

        linear_speed = 0.0
        angular_speed = 0.0

        if moments["m00"] > 0 and self.regions["front"] > 0.8:
            # Centroid calculation
            cx = int(moments["m10"] / moments["m00"])
            cy = int(moments["m01"] / moments["m00"])

            # Visual markers
            cv2.circle(frame, (cx, cy), 6, (255, 0, 0), -1)
            cv2.circle(frame, (width // 2, height // 2), 6, (0, 0, 255), -1)

            # Horizontal error (lane deviation)
            error_x = cx - (width / 2)

            # Base forward motion
            linear_speed = 0.3
            angular_speed = -error_x / 100.0

            # Reactive obstacle avoidance
            if self.regions["front_right"] - self.regions["front_left"] > 1.0:
                rospy.loginfo("Obstacle detected: turning RIGHT")
                linear_speed = 0.2
                angular_speed = -0.4

            elif self.regions["front_left"] - self.regions["front_right"] > 1.0:
                rospy.loginfo("Obstacle detected: turning LEFT")
                linear_speed = 0.2
                angular_speed = 0.4

        else:
            rospy.logwarn("No valid lane detected or obstacle ahead. Stopping.")
            linear_speed = 0.0
            angular_speed = 0.0

        # Publish velocity command
        self.cmd_msg.linear.x = linear_speed
        self.cmd_msg.angular.z = angular_speed
        self.cmd_pub.publish(self.cmd_msg)

        # Visualization (for debugging and tuning)
        cv2.imshow("Camera View", frame)
        cv2.imshow("Color Mask", mask)
        cv2.imshow("Masked Result", masked_result)
        cv2.waitKey(1)


if __name__ == "__main__":
    try:
        LaneFollowerUGV()
    except rospy.ROSInterruptException:
        pass
