import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
from std_srvs.srv import SetBool

collected_data_c = []
collected_data_j = []



class iitk(Node):
    def __init__(self):
        super().__init__('yash3')
        self.subscription = self.create_subscription(Float64MultiArray, 'end_effector_position', self.listener_callback, 10)
        self.subscription_2=self.create_subscription(Float64MultiArray, '/joint_states', self.listener_callback2, 10)
        self.srv = self.create_service(SetBool, 'data_collection', self.handle_data_collection)
        self.data_collection_active = False




    def listener_callback2(self, msg):
        if self.data_collection_active:
            global collected_data_j
            collected_data_j.append(msg.data)
            self.get_logger().info(f"Collected Joint Angles: {msg.data}")




    def listener_callback(self, msg):
        if self.data_collection_active:
            global collected_data_c
            collected_data_c.append(msg.data)
            self.get_logger().info(f"Collected End Effector Position: {msg.data}")

    def handle_data_collection(self, request, response):
        if request.data:
            self.data_collection_active = True
            response.success = True
            response.message = "Data collection started."
            self.get_logger().info("Data collection started.")
        else:
            self.data_collection_active = False
            response.success = True
            response.message = "Data collection stopped."
            self.get_logger().info("Data collection stopped.")
        return response
    

def main(args=None):
    rclpy.init(args=args)
    node = iitk()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

    i=min(len(collected_data_c), len(collected_data_j))

    for i in range(i):
        print(f"End Effector Position: {collected_data_c[i]} | Joint Angles: {collected_data_j[i]}")