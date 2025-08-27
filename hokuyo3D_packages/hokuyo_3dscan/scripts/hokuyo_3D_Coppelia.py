#!/usr/bin/env python
# -*- coding: utf-8 -*-
import rospy
#from std_msgs.msg import Int16
#from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Quaternion

from math import sqrt, atan2, exp, atan, cos, sin, acos, pi, asin, atan2
#from tf.transformations import euler_from_quaternion, quaternion_from_euler
from tf.transformations import quaternion_multiply, quaternion_matrix, random_rotation_matrix
from time import sleep
import tf
import sys
import numpy as np
from multiprocessing import Lock

#import time
from std_msgs.msg import Float32
from std_msgs.msg import Bool

from optparse import OptionParser


# Frequencia de simulacao no stage
global freq
freq = 40.0  # Hz

global dxl_io
global pos_n
pos_n = 0

mutex = Lock()

class hokuyo_3d:
	def __init__(self):

		self.pos_n = 0.0
		self.rot_m = random_rotation_matrix(np.random.rand(3))
		self.quat = [0.0, 0.0, 0.0, 1.0]

		rospy.init_node('Hokuyo_transform', anonymous=True)
		rospy.Subscriber("/scan", LaserScan, self.callback_laser)
		rospy.Subscriber("/dynamixel_pos", Float32, self.callback_motorPos)
		# rospy.Subscriber("/dynamixel_quat", Quaternion, self.callback_motorQuat)
		rospy.spin()


	def callback_motorQuat(self, msg):
		self.rot_m = quaternion_matrix([msg.x, msg.y, msg.z, msg.w])
		self.quat = [msg.w, msg.x, msg.y, msg.z]


	def callback_motorPos(self, msg):
		self.pos_n = msg.data


	def callback_laser(self, laser):

		#theta_n = 2*pi*((self.pos_n-2048)/4096.0)

		theta_n = self.pos_n

		x_q = sin(theta_n/2)
		w_q = cos(theta_n/2)
		q1 = [x_q,0,0, w_q] # laser -> servo_frame

		delta = 0.9*pi/180.0
		z_delta = sin(delta/2)
		w_delta = cos(delta/2)
		q_delta = [0,0,z_delta,w_delta]

		q2 = quaternion_multiply(q1,q_delta) # servo_frame correction -> laser rotation by 0.9 degrees


		br = tf.TransformBroadcaster()
		br.sendTransform((0,0,0), q1, rospy.Time.now(), "laser", "servo_frame") # upside
		# br.sendTransform((0,0,0), self.quat, rospy.Time.now(), "laser", "servo_frame") # upside


########### MAIN #####################
if __name__ == '__main__':
	try:
		node = hokuyo_3d()

	except rospy.ROSInterruptException:
		pass
