import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from nav_msgs.msg import Odometry
from tf2_ros import TransformBroadcaster

class TFTree(Node):
    def __init__(self):
        super().__init__('tf_tree')

        self.tf_broadcaster = TransformBroadcaster(self)

        # 定时器：10Hz
        self.timer = self.create_timer(0.1, self.publish_tf)

        self.get_logger().info("TF tree started")

    def publish_tf(self):
        now = self.get_clock().now().to_msg()

        # 1. odom -> base_link (动态，这里用仿真)
        t1 = TransformStamped()
        t1.header.stamp = now
        t1.header.frame_id = 'odom'
        t1.child_frame_id = 'base_link'

        t1.transform.translation.x = 0.0
        t1.transform.translation.y = 0.0
        t1.transform.translation.z = 0.0

        t1.transform.rotation.w = 1.0

        # 2. map -> odom (静态，暂时重合)
        t2 = TransformStamped()
        t2.header.stamp = now
        t2.header.frame_id = 'map'
        t2.child_frame_id = 'odom'

        t2.transform.translation.x = 0.0
        t2.transform.translation.y = 0.0
        t2.transform.translation.z = 0.0

        t2.transform.rotation.w = 1.0

        self.tf_broadcaster.sendTransform([t1, t2])

def main(args=None):
    rclpy.init(args=args)
    node = TFTree()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()