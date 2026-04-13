import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class LaserSim(Node):
    def __init__(self):
        super().__init__('laser_sim')

        self.pub = self.create_publisher(
            LaserScan,
            '/scan',
            10
        )

        self.timer = self.create_timer(0.1, self.publish_scan)
        self.get_logger().info("Laser scan publisher started")

    def publish_scan(self):
        msg = LaserScan()
        msg.header.frame_id = 'laser_frame'
        msg.header.stamp = rclpy.time.Time().to_msg()

        msg.angle_min = -1.57
        msg.angle_max = 1.57
        msg.angle_increment = 0.01
        msg.time_increment = 0.0
        msg.scan_time = 0.1
        msg.range_min = 0.1
        msg.range_max = 10.0

        # 模拟一圈障碍物
        num_readings = 315
        msg.ranges = [3.0] * num_readings

        self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = LaserSim()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
