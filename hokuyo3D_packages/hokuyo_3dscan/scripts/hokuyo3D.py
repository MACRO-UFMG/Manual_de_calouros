#!/usr/bin/env python
# -*- coding: utf-8 -*-
import rospy
#from std_msgs.msg import Int16
#from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan

from math import sqrt, atan2, exp, atan, cos, sin, acos, pi, asin, atan2
#from tf.transformations import euler_from_quaternion, quaternion_from_euler
from tf.transformations import quaternion_multiply
from time import sleep
#from visualization_msgs.msg import Marker, MarkerArray
import tf
import sys
import numpy as np
from multiprocessing import Lock

#import time
from std_msgs.msg import Float32
from std_msgs.msg import Bool

from optparse import OptionParser
import roslib
#roslib.load_manifest('dynamixel_driver')
from dynamixel_driver import dynamixel_io

# Frequencia de simulacao no stage
global freq
freq = 100.0  # 40 Hz

global dxl_io
global pos_n
pos_n = 0

mutex = Lock()

#pontos_laser=LaserScan()
# Toda vez que chega uma mensagem do laser, define a transformação para o frame do servo_motor.
def callback_laser(laser):
    global dxl_io, id
    global pos_n
    #global pontos_laser
    #pontos_laser = laser

    # Tenta ler o valor de posição até 3 vezes
    for i in range(0,3):
        try:
            #with mutex:
            pos_n = dxl_io.get_position(id)
            break
        except:
            print 'ERROR (callback_laser): dxl_io.read fail. try ',i+1
            sleep(0.001)
  
    theta_n = 2*pi*((pos_n-2048)/4096.0)
  
    x_q = sin(theta_n/2)
    w_q = cos(theta_n/2)
    q1 = [x_q,0,0, w_q] # laser0_frame -> servo_frame
  
    delta = 0.9*pi/180.0
    z_delta = sin(delta/2)
    w_delta = cos(delta/2)
    q_delta = [0,0,z_delta,w_delta]
  
    q2 = quaternion_multiply(q1,q_delta) # servo_frame correction -> laser rotation by 0.9 degrees

    #q3 = [-0.5, -0.5, -0.5, 0.5] 
    #q4 = quaternion_multiply(q3,q2) # servo_frame to camera frame
  
    br = tf.TransformBroadcaster()
    #br.sendTransform((0,0,0), q4, rospy.Time.now(), "laser0_frame", "camera") # upside
    br.sendTransform((0,0,0), q2, rospy.Time.now(), "laser0_frame", "servo_frame") # upside
  
  
    #br.sendTransform((0,0,0), (x_q,0,0, w_q), rospy.Time.now(), "laser0_frame", "servo_frame") # upside
    #br.sendTransform((0,0,0), (-0.5, -0.5, -0.5, 0.5), rospy.Time.now(), "servo_frame", "camera") # upside
  
# Rotina primaria
def driver():
    global freq
    global dxl_io, id
    global pos_n
    
    goal_1 = 0#1024
    goal_2 = 4095#3072
    goal_12 = 2047
    motor_speed = 1023 #100 270
    goal_range = 5 #2 8
    
    rospy.init_node("velodyne_node") #inicializa o no "este no"
    port = rospy.get_param('/velodyne_node/port', '/dev/ttyUSB0')
    port2 = rospy.get_param('/velodyne_node/port2', '/dev/ttyUSB1')
    baudrate = rospy.get_param('/velodyne_node/baud', '333333')
    print "port = ", port
    print "baudrate = ", baudrate
    
    conexao_ok = False
    
    # Tantativa de conexao na primeira opcao de porta
    try:
        dxl_io = dynamixel_io.DynamixelIO(port, baudrate)
        dxl_io.set_speed(id, motor_speed)
    except:
        print 'Falha ao tentar conectar em: ', port
        print "port2 = ", port2
        port = port2
    else:
        conexao_ok = True

    try:
        if not conexao_ok:
	       # Tantativa de conexao na segunda opcao de porta
	       dxl_io = dynamixel_io.DynamixelIO(port, baudrate)
	       dxl_io.set_speed(id, motor_speed)
    except dynamixel_io.SerialOpenError, soe:
        print 'velodyne_node ERROR:', soe
    except:
        print 'velodyne_node ERROR.'
    else:    
        print 'Conectado com sucesso na porta: ', port

	#Define uma variavel que controlar[a a frequencia de execucao deste no
	rate = rospy.Rate(freq)
	
	dxl_io.set_angle_limits(id,goal_1,goal_2)

	#Define velocidade do servo
    """
	Join Mode, Multi-Turn mode
	It is a moving speed to Goal Position.
	0~1023 (0X3FF) can be used, and the unit is about 0.114rpm.
	If it is set to 0, it means the maximum rpm of the motor is used without controlling the speed.
	If it is 1023, it is about 117.07rpm.
	For example, if it is set to 300, it is about 34.33 rpm.
	"""
	#dxl_io.set_speed(id, 264) # Aproximadamente 30 rpm ou 0.5 Hz
    dxl_io.set_speed(id, motor_speed)  #200
    dxl_io.set_position(id, goal_1)

    rospy.Subscriber('/scan', LaserScan, callback_laser) #inscreve no topic do laser
    pub_angle = rospy.Publisher('/scan3d/servo_angle', Float32, queue_size = 1)
    pub_new_scan = rospy.Publisher('/scan3d/new_scan', Bool, queue_size = 1)

    new_goal1 = False
    new_goal2 = False

    # Testa se começou a receber informação de posição do servo
    #while pos_n == 0:
    #    rate.sleep()
    #print 'depois_do_while'

    # Loop para fazer o servor ir e voltar em 180 graus, constantemente.
    while not rospy.is_shutdown(): #"Enquanto o programa nao ser assassinado"
        #print 'while print'
        try:
            # with mutex:
            pos_n = dxl_io.get_position(id)
            theta_n = 2*pi*((pos_n-2047)/4096.0)
            #pub_angle.publish(theta_n*180.0/pi )

            if(abs(pos_n - goal_1) <= goal_range):
                dxl_io.set_position(id, goal_12)
                print 'pos_n = ', pos_n

                if(not new_goal1):
                   new_goal1 = True
            	   new_goal2 = False
            	   pub_new_scan.publish(True)
                   pub_angle.publish(theta_n*180.0/pi )		      
            elif (abs(pos_n - goal_12) <= goal_range):
                dxl_io.set_position(id, goal_1)
            	print 'pos_n = ', pos_n
            
                if(not new_goal2):
                    new_goal1 = False
                    new_goal2 = True
                    pub_new_scan.publish(False)
                    pub_angle.publish(theta_n*180.0/pi )
        except:
            print 'ERROR: dxl_io.write fail.'

  	    rate.sleep()

# ---------- !! ---------- !! ---------- !! ---------- !! ----------

# Funcao inicial
if __name__ == '__main__':

    #global id, port, baudrate
    global id
    
    print " == velodyne_node init == "

    parser = OptionParser(usage='Usage: %prog [options] ID', description='Dynamixel topic driver.')
    parser.add_option('-p', '--port', metavar='PORT', default='/dev/ttyUSB0',
                      help='motors of specified controllers are connected to PORT [default: %default]')
    parser.add_option('-b', '--baud', metavar='BAUD', type="int", default=333333,
                      help='connection to serial port will be established at BAUD bps [default: %default]')

    (options, args) = parser.parse_args(sys.argv)

    if len(args) < 2:
        parser.print_help()
        exit(1)

    #port = options.port
    #baudrate = options.baud
    #baudrate = "50000"

    id = int(args[1])
    #goal = int(args[2])

    try:
        driver()
        print " ## velodyne_node end ## "
    except rospy.ROSInterruptException:
        pass


