#include <ros/ros.h>
#include <tf/transform_broadcaster.h>
#include <nav_msgs/Odometry.h>

tf::TransformBroadcaster* br;
bool use_msg_frame_id;   // Se true, usa o frame_id da msg como pai

void odomCallback(const nav_msgs::Odometry::ConstPtr& msg)
{
    tf::Transform transform;
    transform.setOrigin(tf::Vector3(msg->pose.pose.position.x,
                                    msg->pose.pose.position.y,
                                    msg->pose.pose.position.z));
    tf::Quaternion q(msg->pose.pose.orientation.x,
                     msg->pose.pose.orientation.y,
                     msg->pose.pose.orientation.z,
                     msg->pose.pose.orientation.w);
    transform.setRotation(q);

    // Define o pai da TF
    std::string parent_frame = use_msg_frame_id ? msg->header.frame_id : "odom";

    // Usa o timestamp da odometria (NÃO ros::Time::now())
    br->sendTransform(tf::StampedTransform(transform,
                                           msg->header.stamp,
                                           parent_frame,
                                           "base_link"));
}

int main(int argc, char** argv)
{
    ros::init(argc, argv, "odom_to_tf");
    ros::NodeHandle nh("~");  // private namespace (~)

    br = new tf::TransformBroadcaster();

    // Pega parâmetro (default: false → usa "odom" fixo)
    nh.param("use_msg_frame_id", use_msg_frame_id, false);

    ros::Subscriber sub = nh.subscribe("/camera/odom/sample", 10, odomCallback);

    ros::spin();
    delete br;
    return 0;
}

