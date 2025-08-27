#include <ros/ros.h>
#include <geometry_msgs/PoseStamped.h>
#include <geometry_msgs/Twist.h>
#include <tf/transform_listener.h>
#include <cmath>

ros::Publisher cmd_vel_pub;
geometry_msgs::PoseStamped goal_pose;
bool has_goal = false;

void goalCallback(const geometry_msgs::PoseStamped::ConstPtr& msg)
{
    goal_pose = *msg;
    has_goal = true;
    ROS_INFO("Novo goal recebido: x=%.2f, y=%.2f", goal_pose.pose.position.x, goal_pose.pose.position.y);
}

int main(int argc, char** argv)
{
    ros::init(argc, argv, "simple_nav_node");
    ros::NodeHandle nh;

    cmd_vel_pub = nh.advertise<geometry_msgs::Twist>("/cmd_vel", 10);

    ros::Subscriber sub_goal = nh.subscribe("/move_base_simple/goal", 10, goalCallback);

    tf::TransformListener listener;

    ros::Rate rate(10); // 10 Hz
    while (ros::ok())
    {
        ros::spinOnce();

        if (has_goal)
        {
            tf::StampedTransform transform;
            try
            {
                listener.lookupTransform("map", "base_link", ros::Time(0), transform);

                double robot_x = transform.getOrigin().x();
                double robot_y = transform.getOrigin().y();
                double robot_yaw = tf::getYaw(transform.getRotation());

                double dx = goal_pose.pose.position.x - robot_x;
                double dy = goal_pose.pose.position.y - robot_y;
                double dist = sqrt(dx*dx + dy*dy);

                double angle_to_goal = atan2(dy, dx);
                double angle_error = angle_to_goal - robot_yaw;

                // normaliza ângulo para [-pi, pi]
                while (angle_error > M_PI) angle_error -= 2*M_PI;
                while (angle_error < -M_PI) angle_error += 2*M_PI;

                geometry_msgs::Twist cmd;

                if (dist > 0.25)  // tolerância
                {
                    cmd.linear.x = 0.2 * dist;        // proporcional à distância
                    cmd.angular.z = 1.0 * angle_error; // proporcional ao erro angular
                }
                else
                {
                    cmd.linear.x = 0.0;
                    cmd.angular.z = 0.0;
                    has_goal = false;
                    ROS_INFO("Goal alcançado!");
                }

                cmd_vel_pub.publish(cmd);
            }
            catch (tf::TransformException &ex)
            {
                ROS_WARN("TF exception: %s", ex.what());
            }
        }

        rate.sleep();
    }

    return 0;
}

