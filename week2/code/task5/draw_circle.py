#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist


def main():
    rospy.init_node("draw_circle", anonymous=True)
    publisher = rospy.Publisher(
        "/turtle1/cmd_vel",
        Twist,
        queue_size=10
    )

    command = Twist()
    command.linear.x = 1.0
    command.angular.z = 1.0
    rate = rospy.Rate(10)

    rospy.loginfo("Drawing a circle...")

    while not rospy.is_shutdown():
        publisher.publish(command)
        rate.sleep()


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
