import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import math

x=0
y=0
z=0

# for our simplicity we are taking the length of all the links to be 1




class era(Node):
    def __init__(self):
        super().__init__('yash2')
        self.subscription = self.create_subscription(Float64MultiArray, '/joint_states', self.listener_callback, 10)
        self.publisher_ = self.create_publisher(Float64MultiArray, 'end_effector_position', 10)

        # self.timers = self.create_timer(2.0, self.timer_callback)




    def listener_callback(self, msg):
        t1, t2, t3 = msg.data
        global x, y, z
        x=(math.cos(math.radians(t1)))*((math.cos(math.radians(t2)))+(math.cos(math.radians(t2+t3))))
        y=(math.sin(math.radians(t1)))*((math.cos(math.radians(t2)))+(math.cos(math.radians(t2+t3))))
        z=1+(math.sin(math.radians(t2)))+(math.sin(math.radians(t2+t3)))
        robocup=Float64MultiArray()
        robocup.data=[x,y,z]
        self.publisher_.publish(robocup)
        self.get_logger().info(f"End Effector Position: {robocup.data} for joint angles: {msg.data}") 









def main(args=None):
    rclpy.init(args=args)
    node = era()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()