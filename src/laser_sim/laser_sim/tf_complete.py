import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster
import math

class TFComplete(Node):
    def __init__(self):
        super().__init__('tf_complete')
        self.tf_broadcaster = TransformBroadcaster(self)
        self.timer = self.create_timer(0.02, self.publish_tf)
        self.get_logger().info("Complete TF tree started")

    def publish_tf(self):
        now = self.get_clock().now().to_msg()
        transforms = []

        # 1. map -> odom (静态，暂时重合)
        t_map_odom = TransformStamped()
        t_map_odom.header.stamp = rclpy.time.Time().to_msg()
        t_map_odom.header.frame_id = 'map'
        t_map_odom.child_frame_id = 'odom'
        t_map_odom.transform.rotation.w = 1.0
        transforms.append(t_map_odom)

        # 2. odom -> base_link (动态，这里用仿真)
        t_odom_base = TransformStamped()
        t_odom_base.header.stamp = rclpy.time.Time().to_msg()
        t_odom_base.header.frame_id = 'odom'
        t_odom_base.child_frame_id = 'base_link'
        t_odom_base.transform.rotation.w = 1.0
        transforms.append(t_odom_base)

        # 3. base_link -> laser_frame (静态)
        t_base_laser = TransformStamped()
        t_base_laser.header.stamp = rclpy.time.Time().to_msg()
        t_base_laser.header.frame_id = 'base_link'
        t_base_laser.child_frame_id = 'laser_frame'
        t_base_laser.transform.translation.z = 0.1
        t_base_laser.transform.rotation.w = 1.0
        transforms.append(t_base_laser)

        self.tf_broadcaster.sendTransform(transforms)

def main(args=None):
    rclpy.init(args=args)
    node = TFComplete()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()