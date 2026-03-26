import rclpy
from rclpy.node import Node
from std_msgs.msg import Int16

def cd():
    global n
    msg = Int16()
    msg.data = n
    pub.publish( msg)
    n += 1

rclpy.init()

node = Node("talker")  #nodeというオブジェクトを作成

pub = node.create_publisher( Int16, "countup", 10)

n = 0

node.create_timer( 0.5, cd)

rclpy.spin( node)
