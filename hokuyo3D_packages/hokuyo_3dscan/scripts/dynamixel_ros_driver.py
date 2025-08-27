#!/usr/bin/env python
import rospy
from std_msgs.msg import Int16
#from math import sqrt, atan2, exp, atan, cos, sin, acos, pi, asin, atan2
from tf.transformations import euler_from_quaternion, quaternion_from_euler
from time import sleep
from visualization_msgs.msg import Marker, MarkerArray
import tf
import sys


from optparse import OptionParser
import roslib
roslib.load_manifest('dynamixel_driver')
from dynamixel_driver import dynamixel_io



# Frequencia de simulacao no stage
global freq
freq = 20.0  # Hz

global goal_value
goal_value = 0
DXL_GOAL_POSITION_L = 30
DXL_PRESENT_POSITION_L = 36

"""
Join Mode, Multi-Turn mode
It is a moving speed to Goal Position.
0~1023 (0X3FF) can be used, and the unit is about 0.114rpm.
If it is set to 0, it means the maximum rpm of the motor is used without controlling the speed.
If it is 1023, it is about 117.07rpm.
For example, if it is set to 300, it is about 34.33 rpm.
"""



"""
# Rotina para piblicar informacoes no rviz
def send_marker_to_rviz(x_ref, y_ref, Ux, Uy):
    global x_n, y_n, theta_n
    global x_goal, y_goal
    global pub_rviz_ref, pub_rviz_pose

    #Inicializa mensagens do tipo Marker
    mark_ref = Marker()
    mark_vel = Marker()

    # Define um marcador para representar o alvo
    mark_ref.header.frame_id = "/world"
    mark_ref.header.stamp = rospy.Time.now()
    mark_ref.id = 0
    mark_ref.type = mark_ref.SPHERE
    mark_ref.action = mark_ref.ADD
    mark_ref.scale.x = 0.5
    mark_ref.scale.y = 0.5
    mark_ref.scale.z = 0.5
    mark_ref.color.a = 1.0
    mark_ref.color.r = 1.0
    mark_ref.color.g = 0.0
    mark_ref.color.b = 0.0
    mark_ref.pose.position.x = x_ref
    mark_ref.pose.position.y = y_ref
    mark_ref.pose.position.z = 0.25
    mark_ref.pose.orientation.x = 0
    mark_ref.pose.orientation.y = 0
    mark_ref.pose.orientation.z = 0
    mark_ref.pose.orientation.w = 1

    # Define um marcador para representar a "velocidade desejada"
    mark_vel.header.frame_id = "/world"
    mark_vel.header.stamp = rospy.Time.now()
    mark_vel.id = 1
    mark_vel.type = mark_vel.ARROW
    mark_vel.action = mark_vel.ADD
    mark_vel.scale.x = 0.5 * sqrt(Ux ** 2 + Uy ** 2)
    mark_vel.scale.y = 0.2
    mark_vel.scale.z = 0.2
    mark_vel.color.a = 0.5
    mark_vel.color.r = 1.0
    mark_vel.color.g = 1.0
    mark_vel.color.b = 1.0
    mark_vel.pose.position.x = x_n
    mark_vel.pose.position.y = y_n
    mark_vel.pose.position.z = 0.1
    quaternio = quaternion_from_euler(0, 0, atan2(Uy,Ux))
    mark_vel.pose.orientation.x = quaternio[0]
    mark_vel.pose.orientation.y = quaternio[1]
    mark_vel.pose.orientation.z = quaternio[2]
    mark_vel.pose.orientation.w = quaternio[3]

    #Publica os marcadores, que serao lidos pelo rviz
    pub_rviz_ref.publish(mark_ref)
    pub_rviz_pose.publish(mark_vel)

    return

# ----------  ----------  ----------  ----------  ----------
"""



# Rotina callback para a obtencao da pose do robo
def callback_goal(data):

    global goal_value
    goal_value = data.data

    """   
    br = tf.TransformBroadcaster()
    br.sendTransform((x_n, y_n, 0), (x_q, y_q, z_q, w_q), rospy.Time.now(), "/base_pose_ground_truth", "world")
    """

    return


# ----------  ----------  ----------  ----------  ----------





# Rotina primaria
def driver():
    global freq
    global x_n, y_n, theta_n
    global pub_rviz_ref, pub_rviz_pose
    global goal_value


    pos = Int16()

    #i = 0

    pub_pos = rospy.Publisher("/pos", Int16, queue_size=1) #declaracao do topico para comando de velocidade
    rospy.init_node("dynamixel_driver_node") #inicializa o no "este no"
    rospy.Subscriber("/cmd_goal", Int16, callback_goal) #declaracao do topico onde sera lido o estado do robo

    """
    #Inicializa os nos para enviar os marcadores para o rviz
    pub_rviz_ref = rospy.Publisher("/visualization_marker_ref", Marker, queue_size=1) #rviz marcador de velocidade de referencia
    pub_rviz_pose = rospy.Publisher("/visualization_marker_pose", Marker, queue_size=1) #rviz marcador de velocidade do robo
    """

    #Define uma variavel que controlar[a a frequencia de execucao deste no
    rate = rospy.Rate(freq)

    #sleep(0.2)


    try:
        dxl_io = dynamixel_io.DynamixelIO(port, baudrate)
    except dynamixel_io.SerialOpenError, soe:
        print 'ERROR:', soe
    else:



        #Set the moving speed
        #dxl_io.set_speed(2, 127)
        dxl_io.set_speed(2, 255)
        #dxl_io.set_speed(2, 511)
        #dxl_io.set_speed(2, 1023)



        # O programa do no consiste no codigo dentro deste while
        while not rospy.is_shutdown(): #"Enquanto o programa nao ser assassinado"


            #goal_value = 4050
            goal_high = goal_value >> 8
            goal_low = goal_value - goal_high * 256
            dxl_io.write(id, DXL_GOAL_POSITION_L, (goal_low, goal_high))
            rate.sleep()
            x = dxl_io.read(id, DXL_PRESENT_POSITION_L, 2)
            #print 'pos = ', x[6] * 256 + x[5]
            #print 'x = ', x

            pos.data = int(x[6] * 256 + x[5])
            pub_pos.publish(pos)

            """
            # Atualiza uma transformacao rigida entre os sistemas de coordenadas do mapa e do mundo
            # Necessario para o rviz apenas
            br = tf.TransformBroadcaster()
            br.sendTransform((0, 0, 0), (0, 0, 0, 1), rospy.Time.now(), "/map", "world")

            #Chama a funcao que envia os marcadores para o rviz
            send_marker_to_rviz(x_ref, y_ref, Ux, Uy)

            #Espera por um tempo de forma a manter a frequencia desejada
            rate.sleep()
            """


# ---------- !! ---------- !! ---------- !! ---------- !! ----------






# Funcao inicial
if __name__ == '__main__':

    global id, port, baudrate

    parser = OptionParser(usage='Usage: %prog [options] ID', description='Dynamixel topic driver.')
    parser.add_option('-p', '--port', metavar='PORT', default='/dev/ttyUSB0',
                      help='motors of specified controllers are connected to PORT [default: %default]')
    parser.add_option('-b', '--baud', metavar='BAUD', type="int", default=333333,
                      help='connection to serial port will be established at BAUD bps [default: %default]')

    (options, args) = parser.parse_args(sys.argv)

    if len(args) < 2:
        parser.print_help()
        exit(1)

    port = options.port
    baudrate = options.baud
    id = int(args[1])
    #goal = int(args[2])


    try:
        driver()
    except rospy.ROSInterruptException:
        pass


