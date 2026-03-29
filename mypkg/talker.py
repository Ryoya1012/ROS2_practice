import rclpy
from rclpy.node import Node
from person_msgs.srv import Query

def cb( request, response):
   
    if request.name == "佐藤涼耶":
        response.age = 24
    
    else:
        response.age = 255

    return response

rclpy.init()

node = Node("talker")  #nodeというオブジェクトを作成

srv = node.create_service( Query, "query", cb)

rclpy.spin( node)
