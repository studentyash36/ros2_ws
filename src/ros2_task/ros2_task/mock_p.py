import rclpy
from rclpy.node import Node
import random
from std_msgs.msg import Float64MultiArray


class fake(Node):
    def __init__(self):
        super().__init__('yash1')
        self.publisher_ = self.create_publisher(Float64MultiArray, '/joint_states', 10)
        
        self.timer = self.create_timer(2.0,self.mt)

    def mt(self):
        msg = Float64MultiArray()
        msg.data = [random.uniform(-180,180),random.uniform(-180, 180),random.uniform(-180, 180)]
        self.publisher_.publish(msg)
        self.get_logger().info(f"Published: {msg.data}")


    





def main(args=None):
    rclpy.init(args=args)
    node = fake()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()



