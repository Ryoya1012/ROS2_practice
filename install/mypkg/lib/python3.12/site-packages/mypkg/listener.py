import rclpy
from rclpy.node import Node
from std_msg.msg import Int16

def cb( msg):
    node.get_logger().info("Listen: %d" %msg.data)


rclpy.init()

node = Node("listener")

sub = node.create_subscription( int16, "countup", cb, 10)

rclpy.spin( node)
